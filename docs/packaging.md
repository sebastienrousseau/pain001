<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Packaging notes for distribution maintainers

This page is for people packaging `pain001` for a distribution, an
internal artifact repository, or a container base. Users install from
PyPI; see the README.

## Licence grant

Dual-licensed `Apache-2.0 OR MIT` at your option. The wheel carries the
PEP 639 expression `License-Expression: Apache-2.0 OR MIT` and all
three licence files (`LICENSE`, `LICENSE-APACHE`, `LICENSE-MIT`). Every
source file has an SPDX header. The bundled ISO 20022 XSD schemas under
`pain001/templates/` are published by ISO 20022 RA for implementation
use and are redistributed unchanged.

## Minimum toolchain

Python 3.11 or later; policy in
[ADR-0004](adr/0004-python-floor-policy.md). Pure Python, no compiled
extensions, no C dependencies. Optional extras pull in third-party
packages (`fastapi`/`uvicorn`, `pyarrow`, `redis`, `mcp`, `pygls`,
`python-gnupg`, the OpenTelemetry SDK, `lxml`, `paramiko`, `cel-python`
and `holidays`, `cryptography`); the core installs without any of them.

## Dependency pin model

- `pyproject.toml` declares ranges; `poetry.lock` pins the development
  and test environment and is what CI installs.
- `dependency-baseline.json` records the locked dependency count and
  direct runtime dependency inventory; CI refuses any unapproved
  increase (`make deps-baseline`).
- `requirements.txt` and `.github/requirements/*.txt` are hash-pinned
  (`pip install --require-hashes`) for the Docker image and CI jobs
  and are regenerated with `pip-compile`.
- The lock is audited on every push (`pip-audit`) and reviewed on
  dependency changes (GitHub dependency review).

## Building from source and Unix install contract

```bash
git clone https://github.com/sebastienrousseau/pain001
cd pain001
git checkout v<version>         # a signed tag; see KEYS.asc
python -m pip install build
SOURCE_DATE_EPOCH=$(git log -1 --format=%ct) python -m build
```

`GNUmakefile` provides the FHS staging contract (`PREFIX`, default
`/usr/local`, and `DESTDIR`) for the generated `pain001.1` manpage and
shell completions (`bash`, `zsh`, `fish`), generated at build time from
the Click CLI tree by `scripts/gen_cli_docs.py`:

```bash
make DESTDIR=/tmp/stage PREFIX=/usr install
```

Distribution recipes for Debian (`pkg/deb/`), RPM (`pkg/rpm/`), Arch AUR
(`pkg/aur/`), Homebrew (`pkg/brew/`) and Nix (`pkg/nix/`) live under
[`pkg/`](https://github.com/sebastienrousseau/pain001/tree/main/pkg).

The sdist does not contain the tests. Run them from the tagged git
checkout, with every extra and the development dependencies from the lock:

```bash
poetry install --all-extras --with dev
poetry run pytest -q --no-cov     # the coverage gate is a repo policy, not a package requirement
```

`tests/test_docker_smoke.py` needs a Docker daemon and skips otherwise;
`tests/test_suite_consistency.py` uses stubbed metadata and never
touches the network; `scripts/check_suite_consistency.py` does query
PyPI and is not part of the test run.

## Runtime data

The wheel bundles the data files listed under `include` in
`pyproject.toml`: the message templates, XSD schemas and sample data
(`pain001/templates/`), the JSON schemas (`pain001/schemas/`), the
pain.002 XSDs, the configuration presets, the example corpus and its
schemas, the ISO 2018 name table, the migration mappings, the
Schematron rule sets and the parser test fixtures.

They are read with package-relative paths, so bundled assets resolve
from any working directory. Zipped installs are not supported: the XSD
loader needs real files. Your own data files must still be under the
current working directory.

## Signature, reproducibility and provenance verification

Release tags are SSH-signed with the key in [KEYS.asc](https://github.com/sebastienrousseau/pain001/blob/main/KEYS.asc).
Wheel and sdist builds are reproducible under `SOURCE_DATE_EPOCH` and
verified by `make reproducible` and `ci.yml` (`dist` job).
Release assets on GitHub carry SHA-256 sums, CycloneDX and SPDX SBOMs,
and SLSA Build Level 3 provenance; the container image on GHCR uses
digest-pinned base images and carries a build attestation.
Commands are in [pkg/VERIFY.md](https://github.com/sebastienrousseau/pain001/blob/main/pkg/VERIFY.md).

## Repology and standalone binaries

`pain001` is pure Python; standalone `musl` static binaries do not apply
to the Python package (the container image on GHCR is the self-contained
runtime artifact). No upstream Repology listing across >=2 distributions
is claimed yet; packagers adopting the recipes under `pkg/` are invited
to open an issue so the Repology badge can be added once tracked.
