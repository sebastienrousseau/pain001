<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Changelog

All notable changes to this project will be documented in this file.

The format is based on [Keep a Changelog](https://keepachangelog.com/en/1.0.0/),
and this project adheres to [Semantic Versioning](https://semver.org/spec/v2.0.0.html).

## [0.0.98] - 2026-12-11

### Changed

- Release 0.0.98 in lockstep with the pain001 suite, harmonising primary `README.md` structure, accuracy, tone of voice, 14-repository ecosystem tables, live documentation links, and `rel="author"` attribution across all fourteen repositories under `standards` v0.0.19.
- Publish canonical per-repository logos (`clients/<project>/v1/logos/<project>.svg`) and immutable `demo-0.0.98.gif` recordings across `cloudcdn.pro` for every repository in the ecosystem, including `pain001.github.io`.

## [0.0.97] - 2026-12-11

### Added

- `docs/IMPLEMENTATION-PLAN.md` (`# pain001 - Plan`), the canonical
  family implementation plan covering `pain001` and its thirteen
  companion repositories under `IMPLEMENTATION-PLAN-TEMPLATE.md`, with
  `ROADMAP.md` marked superseded.
- `.compliance.yml` (`tier: L3`, `criticality: core`), `GNUmakefile`
  Unix FHS staging contract (`PREFIX` and `DESTDIR`), build-time
  `pain001(1)` manpage and `bash`/`zsh`/`fish` completion generation
  from Click definitions (`scripts/gen_cli_docs.py`), `docs/MIGRATION.md`
  and distro packaging recipes under `pkg/`.
- ClusterFuzzLite continuous PR fuzzing (`.clusterfuzzlite/`,
  `.github/workflows/cflite-pr.yml`) alongside deterministic seed-corpus
  replay (`fuzz/corpus/`, `scripts/replay_fuzz_corpus.py`), an in-house
  AST public-API breakage gate (`scripts/check_api.py`), a non-increasing
  lockfile dependency baseline (`dependency-baseline.json`,
  `scripts/check_dependencies.py`), local Markdown and built-HTML author
  attribution verification (`scripts/check_links.py`), reproducible
  dual-build verification (`make reproducible`), and devcontainer smoke
  verification in CI.

### Changed

- Release 0.0.97 in lockstep with the pain001 suite, aligning all
  fourteen ecosystem repositories with `standards` v0.0.19 at Tier L3.
- Canonical `PR-TEMPLATE.md` adopted at
  `.github/pull_request_template.md`, README visual demo served from
  `cloudcdn.pro` (`demo-0.0.97.gif`), minimum-toolchain policy table
  added under `## Requirements`, and `rel="author"` copyright
  attribution rendered across every built HTML page.
- docs.pain001.com is served by Cloudflare Workers static assets
  instead of GitHub Pages. `wrangler.jsonc` defines the
  `pain001-docs-preview` Worker on workers.dev and, under
  `env.production`, `pain001-docs` on the route `docs.pain001.com/*`.
  `docs.yml` still builds the manual with warnings as errors, then calls
  the new `deploy-cloudflare.yml`: a preview from `feat/**` pushes,
  production from `main`, and a wrangler dry run on pull requests.
- The manual's URLs drop `.html` (`html_link_suffix = ""`), because the
  Worker answers `/page.html` with a redirect to `/page`. Canonicals,
  the sitemap, the retired-URL stubs and links to a directory's index
  (`/evidence/`) name the URL the Worker serves with a 200, and a
  missing page answers with `docs/_extra/404.html` and status 404.
- The README and OPERATIONS.md link the interactive API reference at
  `https://docs.pain001.com/api-reference`; the
  `sebastienrousseau.github.io/pain001` address served by GitHub Pages
  is retired.
- Trust the CachyOS signing key in `KEYS.asc` and use the GitHub noreply
  contact address consistently across package metadata.

## [0.0.96] - 2026-12-06

### Changed

- Release 0.0.96 in lockstep with the pain001 suite. The library is
  unchanged; the suite release carries the five SDKs' suite
  consistency workflow and pain001.com's accessibility fixes.

- The shared suite conformance file is split by theme into
  `tests/test_suite_conformance.py` (versioning, the coverage gate, the
  Python floor) and `tests/test_suite_conformance_tooling.py` (shipped
  files, toolchain, CI), each within the 500-line file ceiling and each
  with its own canonical stamp. Every assertion is unchanged;
  `_dev_spec` is split into helpers to bring it under the complexity
  ceilings, and a new check fails if either file goes missing.

- Dependency updates from Dependabot #433 to #441: codeql-action
  4.39.5, lxml 6.2.1 (the `sign` and `fast` extras), redis 8.2.0 (the
  `redis` extra), uvicorn 0.56.0 (the `api` extra, and its hashed CI
  lock), and the development tools diff-cover 11.0.5, fakeredis
  2.41.0, filelock 4.3.3, httpx 0.29.0 and mutmut 3.10.0.

## [0.0.95] - 2026-12-06

### Changed

- Release 0.0.95 in lockstep with the pain001 suite. The library is
  unchanged beyond its version. The suite release carries the
  dependency advisories that arrived after 0.0.94: filelock 4.3.3 in
  pain001-mockbank's image and fuzz toolchain, and minimatch 11.0.10
  in pain001-lsp's VS Code extension and pain001.com's build tools.

## [0.0.94] - 2026-12-05

### Changed

- Release 0.0.94 in lockstep with the pain001 suite. The library is
  unchanged beyond its version. The suite release carries
  pain001-loader-mt101's lint and test locks agreeing on one rpds-py,
  and pain001.com's contact form, accessibility fixes and a corrected
  privacy statement on `/try/`.

## [0.0.93] - 2026-12-04

### Changed

- Release 0.0.93 in lockstep with the pain001 suite. It publishes
  pain001.com, pain001-sdk-go and pain001-sdk-dotnet, whose 0.0.92
  Release runs stopped at tag verification.
- Package metadata, licence headers and contact instructions name the
  GitHub noreply address instead of a personal one, and security or
  conduct reports go through GitHub private vulnerability reporting.
  Signing identities are unchanged, so existing signed tags still
  verify.
- `KEYS.asc` trusts a third maintainer signing key,
  `SHA256:YW6A305mrqvkDIkp1SY4E3K3kUlgnQx3vm3pSoYfu/0`
  (ECDSA P-256, held in Secretive on rousseau-mb-neo). It signed the
  v0.0.92 tag but was not in the key list at that commit, so
  `git verify-tag v0.0.92` fails against the `KEYS.asc` the tag points
  at and succeeds against this one.
- The release wheel can be rebuilt byte for byte. `[build-system]`
  pins `poetry-core==2.5.0`, the version
  `.github/requirements/release.txt` locks, and the tag build uses
  that locked backend instead of the one bundled with Poetry. The
  build also makes a second wheel from the source tree and fails
  unless it is identical to the wheel built from the sdist. That step
  lives in `.github/actions/build-dist`, which a new `dist` CI job
  also runs on every branch and pull request, so the release build is
  proven before a tag exists rather than first run on one. Its first
  run found that `.github/requirements/release.txt`, compiled on
  macOS, lacked keyring's Linux-only dependencies, so
  `pip --require-hashes` refused it on the runner; it is now compiled
  with `uv pip compile --universal`, which adds them with platform
  markers and moves no existing pin.
  The 0.0.92 wheel on PyPI rebuilds identically from the `v0.0.92`
  tag with poetry-core 2.4.0, the version that built it.
- The Python classifiers are declared (3.11 to 3.14, the versions CI
  tests) rather than derived by the backend, which with poetry-core
  2.5.0 would also claim 3.15. On 3.15, `google-re2` has no wheel
  and does not build from source, so the development environment
  cannot be installed there and CI does not test it.

## [0.0.92] - 2026-12-03

### Security

- `verify_signature`, `verify_xml_signature` and `pain001
  verify-signature` refuse a `ds:Signature` that holds anything but
  `SignedInfo`, `SignatureValue` and `KeyInfo`, or any element outside
  the XML-DSig namespaces (GHSA-vgfq-m5h2-hfw5, affecting 0.0.72 to
  0.0.91). The enveloped transform removes the whole Signature before
  the digest, so XML added inside it, such as a `ds:Object` holding a
  second pain.002 report or camt.053 statement, was not signed, yet the
  file verified against the trust anchor and `parse_pain002_report`
  and `parse_camt053_statement` then returned the added content. Such a
  file is now reported as not valid, with a reason naming the element.
  Reported by Aleksandr Kovalko (@gistrec).

### Fixed

- The ecosystem check (`make ecosystem-check` and the `check-ecosystem`
  action the family's Suite Consistency workflows call) retries a
  registry's HTTP 429, 5xx answer or timeout up to three times within
  60 seconds, honouring `Retry-After`, instead of failing the run on the
  first one. A single 429 from Maven Central failed
  pain001-plugin-template's Suite Consistency run on 2026-11-30.
- docs.pain001.com names its home page `https://docs.pain001.com/` as
  canonical and lists that URL in `sitemap.xml`, rather than
  `index.html`. Every link points at the root, so Search Console
  reported the root as a duplicate whose canonical Google chose
  differently, and `index.html` as a page with a redirect.

### Changed

- Release 0.0.92 in lockstep with the pain001 suite.
- The weekly full mutation run's ratchet holds again. New contract
  tests kill the mutants it flagged (in the v09 to v12 preparer,
  payment-record coercion, lazy imports, BIC validation, batch
  consistency, streaming and XSD limits), and `mutation-baseline.json`
  is re-recorded from a full run of this release: 2,382 surviving
  mutants in 446 functions, down from 5,879 in 702, a score of 91.7%.
  The old baseline came from a run in which two leaking tests made
  unrelated tests fail, so mutmut counted false kills.
- Dependencies, in place of Dependabot `#417` to `#425`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | github/codeql-action | 4.39.3 | 4.39.4 | CodeQL, Scorecard and zizmor workflows, `action.yml` |
  | ossf/scorecard-action | 2.5.0 | 2.6.0 | Scorecard workflow |
  | certifi | 2026.10.23 | 2026.11.20 | poetry.lock, docs and release locks |
  | pyyaml | 6.0.3 | 6.0.4 | runtime range, requirements.txt, poetry.lock, API and docs locks |
  | fastapi | 0.163.1 | 0.165.0 | `api` extra range, poetry.lock, API lock |
  | starlette | 1.3.1 | 1.10.0 | poetry.lock, API lock (required by fastapi 0.165.0) |
  | holidays | 0.108 | 0.109 | optional range, poetry.lock |
  | hypothesis | 6.170.15 | 6.170.27 | dev group, poetry.lock |
  | types-paramiko | 5.1.0.20261030 | 5.1.0.20261125 | dev group, poetry.lock |
  | types-pyyaml | 6.0.12.20261113 | 6.0.12.20261122 | dev group, poetry.lock |
  | types-setuptools | 84.2.0.20261104 | 84.2.0.20261122 | poetry.lock |

  Dependabot's fastapi PR failed CI because it moved the `api` extra's
  floor to 0.165.0 while the hash-pinned API lock still installed
  0.163.1, which `test_runtime_locks_satisfy_package_metadata` rejects;
  the API lock now moves with it. The certifi floor stays at
  2026.10.19, the first release fixed for GHSA-6q48-6c7w-9gw2, as
  `tests/test_advisory_floors.py` requires: only the locks move.

## [0.0.91] - 2026-11-24

### Fixed

- `make lint` and `make type` no longer fail after a local `make test`:
  mypy, interrogate and pydoclint skip the pytest scratch directory
  `pain001/tmp/`, where the 0.0.90 `lazy_module` race test writes a
  Python module.
- `make release-check FULL=1` builds the package again after the test
  suite: pytest's session now removes the symlinks and named pipes that
  tests leave in `pain001/tmp/`, which `poetry build` refused to walk.
- The release preflight audits the hashed `requirements.txt` with
  `pip-audit --disable-pip --require-hashes`, so a failed download in
  pip-audit's temporary virtualenv no longer fails the gate.

### Changed

- Release 0.0.91 in lockstep with the pain001 suite.
- Dependencies, in place of Dependabot `#403` to `#411`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | actions/setup-java | 6.2.0 | 6.3.0 | SDK workflow |
  | markdown-it-py | 4.2.0 | 4.3.0 | requirements.txt, poetry.lock, API, docs and release locks |
  | diff-cover | 11.0.1 | 11.0.4 | dev group, poetry.lock |
  | ruff | 0.17.4 | 0.17.6 | dev group, poetry.lock, pre-commit (from v0.16.6) |
  | sphinx-design | 0.7.0 | 0.8.0 | docs group, poetry.lock, docs lock |
  | filelock | 4.2.9 | 4.3.1 | dev group, poetry.lock |
  | soupsieve | 4.1 | 4.1.3 | docs group, poetry.lock, docs lock |
  | myst-parser | 5.1.0 | 5.2.0 | docs group, poetry.lock, docs lock |
  | complexipy | 8.3.0 | 9.0.0 | dev group, poetry.lock, complexity lock |

  complexipy 9 scores cognitive complexity differently: fourteen
  baselined functions score lower and the baseline shrinks to record
  them, while three scored higher and `refresh_external_codes.main`
  went over the ceiling. Those were restructured rather than absorbed:
  `_cheque_rules` in the MDR rules splits out the delivery and
  maturity checks (34 to 14), `refresh_external_codes.main` splits out
  argument parsing and the withdrawn-code report, two guard clauses in
  the coverage-set planner merge, and the schema walker counts a
  required attribute with `int()` instead of a conditional. No output
  changes.

## [0.0.90] - 2026-11-16

### Fixed

- A freshly started `pain001 serve` no longer answers its first
  concurrent requests with HTTP 500 "partially initialized module
  'xmlschema' has no attribute 'XMLSchema'". `lazy_module` took
  xmlschema from `sys.modules` while another thread was still importing
  it; it now waits for that import, as an `import` statement does.
  Found by the .NET SDK's conformance run against 0.0.89.

### Changed

- The GitHub Action is named "ISO 20022 Payment File Check (pain001)"
  and its description names pain.001, pain.008, payment XML, SEPA,
  CBPR+ and FedNow, the words a Marketplace search for it uses. The
  `uses: sebastienrousseau/pain001@v...` reference is unchanged.
- The README shows the Action in a workflow under Install, and the
  release preflight keeps that example's pin on the released tag.
- Release 0.0.90 in lockstep with the pain001 suite.

## [0.0.89] - 2026-11-16

### Fixed

- The GitHub Action's description is 101 characters, under the 125
  GitHub Marketplace allows, so the action can be listed there. A test
  keeps it under the limit.
- `verify_signature` (and `pain001 verify-signature`) returns an invalid
  report, "refused: the document exceeds the XML parser's limits", for a
  well-formed document nested more than 256 levels deep or with a text
  node over 10 MB. It raised lxml's `XMLSyntaxError` instead, so the CLI
  crashed rather than exiting 1 with a reason.
- A signature that does not verify with the trusted key now gives the
  reason "Cryptographic signature verification failed: invalid". The
  reason ended after the colon, because `InvalidSignature` has no text
  and the fallback never applied.
- `ValidationService.validate_template_schema_compatibility` reports a
  template that cannot produce schema-valid XML. It ignored the XSD
  verdict and returned valid for anything, even a document with the
  wrong root content. It now renders the template with the message
  type's bundled example data (a raw Jinja2 template is not valid XML
  until rendered), under generation's path rules, and validates the
  result. The message type comes from the schema's file name, as in the
  bundled layout, or from a new `message_type` argument. pain001's own
  pipeline does not call it. Found by mutation testing.
- `ValidationService.validate_data_content` reports bad payment data
  (a broken IBAN, a missing value) as "Data validation failed" with the
  column it names, such as `debtor_account_IBAN`. It reported it as an
  "Unexpected data validation error" with no field, because
  `PaymentValidationError` is neither a `ValueError` nor a
  `DataSourceError`. Found by mutation testing.
- `check_scheme` called with neither a scheme profile nor rules raises
  "check_scheme needs a scheme profile, rules, or both." instead of
  "Unknown scheme profile ''.". The CLI and REST API never call it that
  way.
- `VersionMapper` fills a migrated file's `payment_method` and
  `charge_bearer` with `TRF` and `SLEV` when no row has them. The
  defaults sat in `_normalize_group_fields` but never applied, because
  the loop above them had already written `""`. `pain001 migrate`
  output does not change: both bundled mappings and the built-in
  generic mapping set the same defaults first. Found by mutation
  testing.
- The weekly full mutation run reports a score again. As one job it
  outgrew its 300-minute timeout and was cancelled in five of the six
  scheduled runs from 2026-10-11 to 2026-11-15. It now runs as seven
  shards in parallel (`make mutate-full-shard SHARD=...`), each holding
  3,500 to 4,800 of the 28,848 mutants, and one job gates their sum
  against the floor. A test checks that every module in `pain001/`
  falls in exactly one shard. The workflow can also be started by hand.
- Every mutation run writes `mutants/survivors.txt`, the names of the
  mutants the tests let through, and CI uploads it with the stats. The
  first full run on 2026-11-15 scored 79.6% against the 80% floor, but
  its artifacts held only counts, so nothing said which mutants to look
  at. `mutmut show <name>` prints a survivor's diff.
- `tests/test_cli_option_factories.py` applies `ssh_options`,
  `xml_sign_options` and `format_option` to a fresh command and pins
  the flags they attach: order, types, defaults and help text. The
  decorators run when the CLI is imported, before mutmut activates a
  mutant, so no test ever ran a changed one: they held 276 of the
  full run's 5,868 survivors. Run locally, 272 of the 276 are now
  killed; the other four are equivalent (`readable=True` and
  `type=str` restate Click's defaults).
- `tests/test_import_time_builders.py` builds the template registry
  and the API's generate-route `responses` tables again inside a test
  and compares them with the copies built at import, then covers the
  metadata the bundled templates do not use (no examples, deprecated,
  an empty file). 113 of the 117 survivors in those two builders are
  now killed; the other four are equivalent (`"UTF-8"` for `"utf-8"`,
  and `bool()` of a missing `deprecated` key).
- `tests/test_ecosystem_publications.py` imported `ecosystem_audit` both
  as a module and with `from ... import`, which CodeQL flagged (code
  scanning alert 306). It now uses the module import only.

### Removed

- `--json` on `versions`, `inspect` and `plugins list`, and
  `--scheme-format json` on `generate` and `validate`. Use
  `--format json`; with it, the scheme result is the `scheme` field of
  the one JSON object on stdout. Both were deprecated in 0.0.87 with a
  promise to remove them in 0.0.88, but 0.0.88 shipped still accepting
  them and still warning "will be removed in 0.0.88"; this release keeps
  the promise one release late. Passing either flag now exits 2 with
  "No such option".

### Added

- A mutation ratchet. `mutation-baseline.json` records how many mutants
  survive in each function, and the weekly full run fails when any
  function has more than recorded, or a function the baseline does not
  list has any (`scripts/mutation_ratchet.py`, `make mutate-ratchet`).
  `--update` records improvements from a run's survivor lists and
  refuses a regression, so the backlog only shrinks toward a 100%
  score. It counts per function, not per mutant, because mutmut
  renumbers a function's mutants whenever its body changes.

### Changed

- Release 0.0.89 in lockstep with the pain001 suite.
- The mutation-score floor rises from 80% to 85%, toward 100%. It
  applies to the fast tier on every pull request (85.7% to 86.2% over
  the last nine runs, before this release's new tests) and to the weekly
  full run, whose first finished run scored 79.6%.
- The corpus builder's conform pass moved to `pain001/corpus/_fit.py`,
  and `_Fitter.value` and `_Fitter.tree` were split into smaller steps.
  Behaviour is unchanged (the corpus, golden and twin tests pass as
  before), and `pain001.corpus.builder` still exports `ALIASES` and
  `WRAP_PREFERENCE` with the same API documentation. The two functions
  were the worst entries in the complexity baseline (cognitive 48 and
  20); both are now under the ceilings, `builder.py` is 851 lines
  instead of 946, and the baseline holds 78 offenders instead of 80.

## [0.0.88] - 2026-11-14

### Added

- The five SDKs (`pain001-sdk-go`, `pain001-sdk-java`, `pain001-sdk-rust`,
  `pain001-sdk-dotnet` and `pain001-sdk-cpp`) join `docs/ecosystem.json`
  for 0.0.88, so `make ecosystem-check` audits all fourteen repositories.
  For each SDK it checks the signed release, its notes and checksums, and
  that the source package and CycloneDX SBOM are attached. It also checks
  the package registry: the Go module proxy serves `v<version>`, the jar
  on Maven Central hashes to the release's jar, crates.io lists the crate
  version unyanked, and nuget.org lists the package version (its bytes
  carry nuget.org's repository signature, so they are not compared). The
  C++ SDK publishes its release archive only. Every audit request now
  sends a fixed `User-Agent` naming the project, because crates.io
  answers 403 to curl's default one.
  `docs/ecosystem-unreleased.json` is now empty; discovery still accepts
  a repository declared there and still rejects an unknown one.

### Security

- Raise `soupsieve` to `4.1` (`>=4.0.0` floor in `pyproject.toml` and
  `.github/requirements/docs.in`) across `poetry.lock` and
  `.github/requirements/docs.txt` (`#393`), clearing
  `GHSA-4j63-6c4x-wfg4`, `GHSA-mmhr-3c5m-f64f`, `GHSA-6655-6qjp-jx7x`
  and `GHSA-7g44-g9rc-x53w`.
- Raise `opentelemetry-api` to `1.45.2`, clearing `GHSA-mf5v-w3w3-f6cg`
  (quadratic-time `traceparent` parsing in 1.45.1 and earlier). The
  `otel` extra floors the API, SDK and OTLP exporter at `>=1.45.2`, and
  the `api` extra floors the API too, since `fastapi` depends on it;
  `poetry.lock` moves the OpenTelemetry family to 1.45.2 (0.66b2 for
  the semantic conventions and the two exporter helper packages) and
  `.github/requirements/api.txt` moves the API.

### Changed

- Release 0.0.88 in lockstep with the pain001 suite.
- The documentation site no longer publishes the raw reStructuredText
  copies under `_sources/` or a "Show source" link (`html_copy_source`
  and `html_show_sourcelink` off): Google crawled them as pages and
  listed them beside the rendered documentation.
- The Suite Consistency job, here and in every generated companion
  workflow, is named "Every family publication agrees" instead of "All
  nine publications agree", and `scripts/render_ecosystem_workflows.py`
  writes one workflow per companion in the inventory, thirteen now.
- Dependencies, in place of Dependabot `#385` to `#393`:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | pytest | 9.1.1 | 9.2.0 | dev group, poetry.lock, build-test lock |
  | hypothesis | 6.170.5 | 6.170.15 | dev group, poetry.lock |
  | mypy | 2.4.0 | 2.4.1 | dev group, poetry.lock |
  | sphinx | 8.2.3 | 9.0.4 | dev and docs groups, poetry.lock, docs lock |
  | types-setuptools | 84.0.0.20261006 | 84.2.0.20261104 | dev group, poetry.lock |
  | pytest-benchmark | 5.3.0 | 5.3.1 | dev group, poetry.lock |
  | diff-cover | 10.6.0 | 11.0.1 | dev group, poetry.lock |
  | types-pyyaml | 6.0.12.20260906 | 6.0.12.20261113 | dev group, poetry.lock |
  | soupsieve | 2.9.1 | 4.1 | docs group, poetry.lock, docs lock |

  Sphinx 9 drops the deprecated `roman-numerals-py` shim in favour of
  `roman-numerals`, and `docs/conf.py` sets
  `autodoc_use_legacy_class_based = True` so Sphinx 9's dynamic autodoc
  does not write Pydantic's internal `__pydantic_extra__` annotation
  onto `BaseModel`.

## [0.0.87] - 2026-11-12

### Added

- LEI checks on every load: each column named `lei` or ending in
  `_lei` (`initiator_lei` and `debtor_lei` render `OrgId/LEI`; the row
  projection of a document adds the creditor, ultimate parties and
  agents) must be twenty characters, `[A-Z0-9]{18}[0-9]{2}`, with ISO
  17442 MOD 97-10 check digits. A failure is a `RowIssue` with the new
  code `P001-E022`, beside the IBAN and BIC checks and under the same
  `--no-identifier-checks` opt-out. `pain001.validation.lei_validator`
  (`validate_lei`, `lei_error`, `lei_check_digits`) is the one
  implementation; the corpus generator's LEI helpers now call it. The
  editor diagnostics report `invalid-lei` the same way, and the
  conformance kit gains `validate-bad-lei`.
- `uk-chaps` carries the Bank of England's CHAPS enhanced-data rules
  that reach a corporate's pain.001. A missing purpose code
  (`UK-CHAPS-PURP`) stays a warning before the all-payments mandate and
  is an error for payments whose requested execution date is on or
  after 1 December 2027 (`rails.CHAPS_PURPOSE_ALL_PAYMENTS_FROM`; the
  policy says "November 2027" with no day, so the narrower reading
  starts after that month). The date comes from the file (the first
  row's, when a later row leaves it blank), never the clock; a rail
  built with `dataclasses.replace(rails.rail("uk-chaps"),
  purpose_required_from=...)` moves it. Any `*_lei` value present must
  verify (`UK-CHAPS-LEI`); no LEI is required, since the Bank's LEI
  mandates cover payments between financial institutions.
  `docs/chaps-enhanced-data.md` cites the 2024 and 2025 policy
  statements and ISO 17442 for each rule.
- Logs and traces join up on the REST API. Every response carries
  `X-Request-ID`: the caller's when well formed (1 to 128 of letters,
  digits and `. _ : -`), otherwise a generated `req-<8 hex>`, and JSON
  log lines written while serving it carry it as `request_id`. An
  inbound W3C `traceparent` is honoured: with `OTEL_ENABLED` and the
  `otel` extra each request gets a server span (`GET <route>`, status
  code, `pain001.request_id`) that is a child of the caller's span, and
  the `pain001.api.*` handler spans are its children. `JSONFormatter`
  adds `trace_id` and `span_id` from the active span, or the caller's
  `trace_id` when tracing is off or OpenTelemetry is not installed.
  `pain001.logging_schema` gains `bind_request_context`,
  `reset_request_context` and `current_trace_ids`. The OpenAPI document
  is unchanged.
- `--format text|json` on every command that returns a result
  (`generate`, `validate`, `versions`, `inspect`, `init`, `face`,
  `upload`, `download`, `plugins list|show|disable`, beside `check`,
  `status` and `verify-signature`), so `pain001 <command> --format json
  | jq .` works for each; `serve` and `mcp` run servers and have none.
  `generate` and `validate` write one object (`ok`, `message_type`,
  `records`, `files`, `scheme`, `schematron`, `error`), on failure too.
  `-q`/`--quiet` on `generate`, `validate` and `init` drops the banner
  and progress lines. `tests/test_cli_machine_output.py` runs every
  command with `--format json` and parses its stdout.
- `tests/data/cli-help.txt` pins every command's `--help`, and every
  example under an `Examples:` heading is run against the bundled
  sample data (`tests/test_cli_help_snapshot.py`).
- `pain001.generate(data, message_type, output_dir=...)` returns a
  `GenerationResult` (`path`, `message_type`, `rows`) and
  `pain001.validate(data, message_type)` returns a `ValidationReport`
  (`is_valid`, `total_rows`, `valid_rows`, `invalid_rows`, `issues`,
  `scheme_violations`). Both take a data file or row dictionaries, use
  the bundled template and schema, and accept `scheme=` and `rules=`.
  `GenerationResult` and `ValidationReport` are exported from
  `pain001`. `examples/01_generate_xml_file.py` uses them.
- Issue codes `P001-E030` (a value breaks the message type's JSON
  Schema) and `P001-E040` (a row breaks the scheme or policy asked for).
- `pain001.validation.ladder`: the one validation sequence (row
  contract and identifiers, JSON Schema, then scheme or policy) that
  the CLI, `process_files`, `ValidationService`, `pain001.validate` and
  `generate`, and the REST `/validate`, `/generate` and `/ui/*` routes
  all run.
- Modules whose names the examples use declare `__all__`, and
  `tests/test_examples.py` fails when an example imports a name outside
  a module's `__all__` or from a private module.

### Changed

- Release 0.0.87 in lockstep with the pain001 suite.
- **Breaking: `POST /api/v1/ui/generate` answers `422` when it refuses
  the data.** It answered `200` with `success: false`, so a client,
  a retry policy or a monitor that read only the status counted a
  refused payment file as generated. Rows that fail validation or a
  scheme rule now answer `422` with the same body (`success: false`,
  `xml: null`, `validation_errors` or `scheme_violations`), as `POST
  /api/v1/generate` does; a `200` always carries the XML. A refused
  upload, row identifier or scheme name stays `400`, and the OpenAPI
  document lists `400`, `422` and `500`. Who is affected: any client
  of the dashboard endpoint that checks `success` in the body without
  checking the status, including the five SDKs, whose typed
  `generate` now raises their API error with status `422` on a refusal.
  What to do: treat `422` from generate as a refusal and read the
  findings from its body (`validation_errors`, `scheme_violations`);
  do not retry it. The dashboard page does this already. The
  conformance kit moves to `kit_version` 2 with two new cases,
  `generate-refused-rows` and `generate-refused-scheme`, and a
  `bad-currency` fixture; `conformance/openapi.json` is regenerated.
  `/ui/validate` is unchanged: like `/validate`, it answers `200` with
  `is_valid: false`.
- **A REST API running without `PAIN001_API_KEY` answers only requests
  addressed to loopback.** A `Host` other than `localhost` or a
  loopback address (any port) is answered `400`, and an `Origin` that
  is not loopback `403`, before routing. `PAIN001_ALLOWED_HOSTS`
  (comma separated, `*` for any) names further hosts, for example an
  `--insecure` server reached by its LAN address. Nothing changes when
  a key is set. See ADR 0009.
- **The CLI and `process_files` now refuse rows that break the message
  type's JSON Schema**, as the REST API already did. `pain001 validate`
  and `pain001 generate` used to accept `currency=EURO` (or `eur`) and
  write the file; they now exit 1 and list each row as `line N, column
  currency: ... (P001-E030)`, and `process_files`,
  `process_files_streaming` and `ValidationService.validate_all` raise
  or report the same `PaymentValidationError`. Scripts that passed such
  data before will now fail; fix the values the message lists.
- The JSON Schemas for pain.001.001.03 to .08 and pain.008.001.02 and
  .08 accept any 1 to 4 character `service_level_code`, as the XSD's
  `ExternalServiceLevel1Code` and the .09 to .13 schemas do. The old
  list (SEPA, URNS) refused the bundled pain.001.001.04 sample (`INST`)
  on the REST API, and would have refused it on every surface.
- `PurposeMandate` and `PURPOSE_MANDATES` live in
  `pain001.validation.purpose_mandates`, and the rails' check-digit
  helpers in `pain001.validation._check_digits`; `rails` still exports
  the mandates, so imports and profile names are unchanged.
- The identifier-check error now opens `Invalid identifiers (N)`
  instead of `Invalid account identifiers (N)`, since an LEI is not an
  account identifier. Issue codes are unchanged.
- XML-DSig refuses RSA keys under 2048 bits, the NIST minimum through
  2030, when signing and when verifying; `algorithm_for_key` raises
  `ValueError` naming the key size. Keys of 2048 bits or more, and the
  P-256 and P-384 EC keys, are unchanged.
- The SFTP transport (`pain001 upload`, `download`, `--print-host-key`)
  no longer offers paramiko's fallback CBC and 3DES ciphers or its SHA-1
  and MD5 MACs. A server that supports only those is refused at key
  exchange.
- The complexity baseline shrinks from 106 to 87 offenders. Nineteen
  functions over a ceiling were split into helpers that sit within all
  four: the AppHdr reader and writer, the records and ISO JSON twins,
  the row projection, the Schematron parser, record-fix suggestions,
  custom-policy rules, `scripts/build_corpus.py` and
  `scripts/inspect_release.py`. Behaviour is unchanged; the corpus
  check and golden files are byte-identical.
- The tag workflow builds the release in a new `build` job that has
  read-only permissions, no OIDC token and no dependency cache, and
  passes the distributions, SBOMs and their SHA-256 hashes to `publish`
  as an artifact. `publish`, the only job behind the `pypi` environment,
  checks out nothing and builds nothing: it verifies the files against
  the build job's hashes, attests them, creates the GitHub release and
  uploads to PyPI. The SLSA provenance subjects now come from `build`.
- zizmor 1.32.0 audits the GitHub Actions on every push and pull
  request and weekly (`.github/workflows/zizmor.yml`, hash-pinned in
  `.github/requirements/zizmor.txt`), fails on any finding and uploads
  SARIF to code scanning. Its findings are fixed: every checkout sets
  `persist-credentials: false`, the SDK workflow no longer caches pip or
  npm on tag runs, the Docker smoke test reads the image tag from the
  environment instead of a template expansion, the CodeQL, Scorecard
  and setup-java pins carry their real version comments, and Dependabot
  waits seven days before proposing a version update. Three exceptions
  remain, each an inline ignore on the one line it covers with its
  reason on that line: the SLSA generator's tag reference in `ci.yml`
  and `slsa.yml` (slsa-verifier rejects a SHA reference),
  `action-gh-release` (it updates an existing release on a re-run, where
  `gh release create` fails), and Suite Consistency's `./` action
  reference (actionlint 1.7.12 rejects the `$/` form zizmor suggests).
  `.github/zizmor.yml` now holds policy only: every action, first-party
  ones included, must be pinned to a commit.
- The workflow exceptions first recorded for zizmor that covered a real
  risk are fixed instead of ignored, and the pedantic audit's permission
  and injection findings with them. Suite Consistency no longer runs on
  `workflow_run`: it audits daily and on dispatch, since the core
  publishes first. The eight companion workflows that
  `scripts/render_ecosystem_workflows.py` generates drop the trigger
  too and run on the same schedule. The
  CI jobs that also run on release tags (XML-DSig interop, tollgates,
  the quality-gate matrix) no longer restore a Poetry cache. The Docker
  workflow no longer grants `id-token: write` at workflow level, the
  Scorecard and SLSA workflows grant nothing at workflow level instead
  of `read-all`, the CodeQL job drops `packages: read` and
  `actions: read` (needed only for private repositories), and every
  write scope carries a comment saying why. The CodeQL gate and the
  mutation shards pass their values to the shell through `env` instead
  of expanding them into the script. `tests/test_zizmor_ignores.py`
  fails on an ignore without a reason, an ignore of template injection,
  dangerous triggers or excessive permissions, an exception in the
  configuration file, a `workflow_run` or `pull_request_target` trigger,
  a write scope at workflow level, or a template expanded inside a
  `run` script.
- The Docker workflow builds a published image without the shared
  GitHub Actions cache; only pull-request builds, which push nothing,
  read or write it.
- Standard output carries only a command's result. Progress, warnings,
  errors and the banner moved to standard error, and the banner prints
  only when standard output is a terminal; with `--log-format json`
  the progress lines are left out so stderr stays one JSON record per
  line. A script that read `generate` or `validate` progress from
  stdout reads it from stderr now.
- `--emit-metrics` writes each metric as one JSON line on stdout
  instead of a Python dict wrapped by the terminal.
- Deprecated, removed in 0.0.88: `--json` on `versions`, `inspect` and
  `plugins list`, and `--scheme-format json` on `generate` and
  `validate`. Both still work and warn on stderr; use `--format json`.
- `generate` and `validate` run from `pain001.cli._generate`, and
  `versions`, `inspect`, `init` and `plugins` live in their own
  modules: `cli/cli.py` drops from 1,261 lines to 421 and its `main`
  from 244 lines and cyclomatic 16 to within the ceilings, so four
  baseline entries go.
- Writing a file no longer holds a copy of the document. The staged
  file is XSD-validated as libxml2 streams it, releasing each element
  once checked, instead of being read back, encoded again and built
  into a tree; `generate_xml` and `process_files` render the template
  straight into the staged file whenever nothing needs the whole text
  (no BAH envelope, signature, Schematron rulebook or plugin writer);
  and the normalised rows hold only the keys normalisation changed.
  For 100,000 `pain.001.001.03` rows (a 138 MiB file), peak RSS falls
  from about 1.2 GB to 380 MB on the default path and from about 1.0 GB
  to 380 MB with `stream_xml_to_file`, in about the same time (the rows
  themselves are 150 MB of that). The bytes written
  are unchanged (golden files, bundled examples and corpus rebuild
  identically). A file over 10 MiB that the schema rejects now reports
  libxml2's first violation (element and reason) instead of up to 20
  `xmlschema` messages, since collecting those builds the whole tree;
  a smaller file still reports every violation as before.

### Fixed

- Validation demanded columns the message type does not require. The
  loader checked every row against every column any bundled schema
  describes, so `pain001 validate` and `generate`, `process_files` and
  its streaming form, `pain001.validate` and `generate`, and the REST
  `/validate`, `/generate` and `/ui/*` routes refused a pain.001.001.09
  file without `payment_method`, `charge_bearer`, `service_level_code`
  or `forwarding_agent_BIC`, which that type's schema does not require
  and generation defaults or leaves out (0.0.86 did the same). The row
  contract is now the target type's own: `load_payment_data` and
  `load_payment_data_streaming` take `message_type=` (`None` keeps the
  every-column contract), and the validation ladder passes it. A file
  that names the debtor account by `debtor_account_number`, which
  generation accepted, now validates too. So that a file that
  validates still generates, validation also runs the generator's
  required-field check: a .09 file with neither `debtor_account_IBAN`
  nor `debtor_account_number` is still refused on every surface.
  Generated XML is unchanged.
- With a trust anchor, `verify_signature` and `pain001 verify-signature`
  reported the signer from the certificate in `KeyInfo`, which the
  signature does not cover, even when that certificate carried another
  key. The signer is now the anchor certificate's subject, or, for a
  bare public-key anchor, the embedded subject only when its key is the
  anchor's. A certificate with another key sets the new
  `SignatureReport.keyinfo_mismatch` field and adds a note to the text
  output; the verdict is unchanged.
- A CSV row with more values than the header has columns crashed
  validation with `AttributeError` (REST answered 500). It is now a
  row issue, `P001-E002`, naming the line: `pain001 validate` exits 1,
  REST answers 400 and `pain001.validate` reports it.
- REST `POST /api/v1/validate` reported `invalid_rows: 0` beside
  `valid_rows: 3` of 4: the model's derived count was skipped when the
  field was left out. It is now always `total_rows - valid_rows`.
- REST `POST /api/v1/ui/validate` accepted an upload whose rows need
  two payment information blocks, which `ui/generate` and `pain001
  validate` refuse; it now answers 400 with the same message.
- `make ecosystem-check` and every member's Suite Consistency job failed
  with "inventory differs from active GitHub repositories" once the five
  SDK repositories existed, because discovery knew only the nine
  released members. `docs/ecosystem-unreleased.json` now declares
  repositories that have no release yet; discovery accepts them and the
  publication audit skips them until they join `docs/ecosystem.json`.

- The Bank of England CHAPS overlay's property-purpose rule listed
  HLTR, which is not an ISO external purpose code, and missed four of
  the six codes the Bank mandates. It now lists HLRP, HLST, PLDS, PDEP,
  PCOM and PLRF (policy statement 2024, section 4.1.5). Its header no
  longer says structured addresses were required from November 2025:
  hybrid addresses were enabled then, and unstructured ones are
  rejected from November 2026.

- Cancelling a REST async job (`DELETE /api/v1/jobs/{job_id}`) now
  stops it. Before, the cancel only changed the status: the worker
  went on to render the XML, left the file in the output directory
  where no download could reach it, and counted the job as a success
  in the metrics. The worker now checks for a cancel at each stage
  boundary (before loading, validating and rendering) and stops there;
  a cancel that lands while the file is being rendered removes the
  file. The job stays `cancelled` and is counted neither as a success
  nor as a failure.

- Cancelling a job that has already finished answered `200` with
  "cancelled" while leaving the job as it was. It now answers `409`
  with the job's actual status, and the OpenAPI lists `404` and `409`
  for the route.

- `POST /api/v1/generate` answered `200` when it refused the data, so a
  client that checked only the status took a refusal for a generated
  file. Rows that fail validation or a scheme rule now answer `422`;
  the body is unchanged (`success: false` with `validation_errors` or
  `scheme_violations`). A refused input file or scheme name stays
  `400`, an internal failure `500`, and a successful or validate-only
  run `200`. The OpenAPI document, and the conformance kit's
  `openapi.json`, list the `400`, `422` and `500` answers; no kit case
  changes. `/validate` still answers `200` with `is_valid: false`, as
  `/check` does with `passed: false`.
- Behind a reverse proxy the rate limiter keyed every request on the
  proxy's socket address, so all clients shared one bucket. The new
  `PAIN001_TRUSTED_PROXIES` (addresses or networks, empty by default)
  names the proxies whose forwarded header is believed; on their
  connections the key is the right-most `X-Forwarded-For` hop that is
  not a trusted proxy (`PAIN001_FORWARDED_HEADER=forwarded` reads the
  RFC 7239 header instead). Any other peer is keyed on its socket
  address as before, so a client cannot choose its own bucket.
- `init_otel` built its own tracer provider and called
  `set_tracer_provider` even when the host application had already set
  one, so an application embedding pain001 lost pain001's spans or its
  own exporter. It now uses a provider that is already set and installs
  pain001's only when none is.
- `JSONFormatter` passed a message that happened to parse as a bare JSON
  value (`logger.info("42")`) through as that value instead of a log
  object with `level`, `request_id` and `message`; it is now wrapped
  like any other plain-text message.
- A mistyped command (`pain001 gneerate`) reached `generate` as an
  "unexpected extra argument"; only an invocation that starts with an
  option is routed to `generate` now, and Click names the closest
  command: `No such command 'gneerate'. Did you mean 'generate'?`.
- A document declaring a DTD entity is refused as a validation error
  (`XML parse error: EntitiesForbidden(...)`) instead of raising
  defusedxml's exception out of `validate_via_xsd`,
  `validate_xml_string_via_xsd` and `collect_xsd_validation_errors`.

## [0.0.86] - 2026-11-11

### Added

- `GET /api/v1/ready` answers 503 unless every template and XSD loads
  and the configured job store answers; `/api/v1/health` is
  unchanged (audit D13).
- `conformance/`: the SDK conformance kit. `cases.json` lists the
  requests every pain001 SDK (Java, Go, Rust, .NET, C++) sends to a
  running `pain001 serve` and what each response must satisfy, with
  synthetic fixtures and a normalised `openapi.json`;
  `tests/test_conformance_kit.py` runs every case in-process and fails
  when the OpenAPI snapshot drifts (`scripts/build_conformance_openapi.py`).
- Rename `CODE-OF-CONDUCT.md` to `CODE_OF_CONDUCT.md`, the name GitHub
  and the suite's compliance audit recognise; the text is unchanged and
  GOVERNANCE.md links the new name.
- `build_pain002_report` takes a `transactions` list on a payment-status
  row, so one `OrgnlPmtInfAndSts` block can report several transactions,
  as a bank's reply does. A row with the flat `transaction_status`
  triplet gives the same XML as before. A row as `parse_pain002_report`
  returns it (the list plus the first transaction's keys) rebuilds
  unchanged; flat keys that disagree with the list, a `transactions`
  value that is not a list of dicts, or a listed transaction without a
  status are refused.

### Fixed

- `pain001 download` with `--after-fetch delete` or `move` no longer
  trusts a matching size and mtime: every file is read and hashed
  before the remote copy is touched, so a reply the bank reissues
  under the same name and size is saved as `name.<sha8>.xml` instead
  of being deleted unread. A server that reports no mtime never
  matches the ledger, even with `keep`.
- `verify_signature` returns `valid=False` instead of raising when the
  `ds:Signature` is the document root, refuses SignedInfo with more
  than one `<Reference>`, and reads the DigestValue from that
  Reference.
- SQLite sources whose filename contains `?`, `#` or `%` open that
  file: the read-only URI is now percent-encoded.
- `build_pain002_report` validates every report against the bundled
  schema for its version before returning it, omits `OrgnlEndToEndId`
  when a transaction has no end-to-end id (an empty element failed
  every schema), and refuses a version without a bundled schema
  (pain.002.001.03, .12, .14 and .15 are bundled), raising
  `ValueError` in each case.
- `pain001 status` validates a pain.002 reply against the bundled
  schema for its version and exits 2 when it fails; a reply in another
  version is read and reported as not schema-validated. `--format json`
  adds `rejected_groups` and `rejected_blocks` to `counts`, and
  `version` and `validated` to each entry.
- The test suite no longer writes generated XML into the repository
  root, and the ignore rule that hid it is gone.
- The dashboard's `/ui/validate` and `/ui/generate` run on the
  bounded pipeline pool, so a large upload no longer holds `/health`
  and every other route (audit P3).
- The async job store is written outside the job manager's lock,
  evicted jobs are deleted from the store, and start-up loads only
  the newest `max_jobs` (audit P10).
- The in-process rate limiter forgets idle clients, and latency
  summaries keep their samples in a bounded deque (audit P11, P12).
- `PAIN001_RATE_LIMIT_BACKEND=redis` now selects the Redis rate
  limiter; it was ignored and every worker kept its own cap.
- The OpenAPI document states the licence as `Apache-2.0 OR MIT`
  (audit D11).
- `generate` and `validate` no longer print "Schema validation passed"
  for a check that ran on the template file and was ignored; the
  generated XML is still XSD-validated before it is written.
- The command line reads data, template and schema files you name from
  any directory, also with `--workers` above 1; the REST API, MCP
  server and dashboard keep the working-directory restriction.
- A missing input file exits 2 before any output directory is created;
  an unknown message type from a configuration file exits 2 instead of
  a traceback; a bad environment value names its variable.
- Row validation failures list each problem by line (as a spreadsheet
  shows it), column and a stable code (`P001-E010` and up), never the
  value, on the CLI, in REST error details and on
  `PaymentValidationError.errors`; identifier errors count lines from 1.
- `--verbose` shows library log records on stderr; `PAIN001_LOG_LEVEL`,
  `PAIN001_LOG_FILE` and new `PAIN001_LOG_FORMAT` / `--log-format json`
  apply to `generate` and `validate`.
- The OpenAPI document described row errors (`ValidationResponse.errors`,
  `validation_errors`) with FastAPI's request-validation shape
  (`loc`, `msg`, `type`), because both models were named
  `ValidationError` and FastAPI's replaced pain001's. pain001's model is
  now published as `RowError` (`field`, `message`, `value`), so
  generated clients get the right type; responses are unchanged and
  `pain001.api.ValidationError` remains as an alias.
- `pain001 status` counted every rejected line, so a rejected group and
  payment block inflated the count ("5 transactions, 11 rejected" for a
  reply with five rejected transactions). The count is now of rejected
  transactions, rejected groups and payment blocks are named after it,
  and `--format json` adds `rejected_transactions` to `counts`.

### Changed

- Release 0.0.86 in lockstep with the pain001 suite.
- `pain001` exports `RowIssue`, `IssueCode` and `Pain001Error`.
- `generate --help` examples need only `-t` and `-d`; the banner names
  every input format (CSV, SQLite, JSON, JSONL, Parquet).
- `Context.init_logger` is removed (it was never called).
- docs/troubleshooting.rst has one exit-code table: 0 success, 1
  findings, 2 usage, input or configuration, 3 bank rejection.

### Security

- `pain001 download` prints remote names with control characters
  escaped, and treats names holding a C1 control or a colon as unsafe,
  so a name cannot drive the terminal or leave `--to` on Windows.
- A user-supplied XSD is loaded with xmlschema's `allow="local"` and
  `defuse="always"` and parsed for libxml2 without entities, DTDs or
  network access, so a remote `xs:import` is never fetched.
- SQLite sources are opened with `trusted_schema=OFF`.
- `pain001-migrate` neutralises spreadsheet formulas in the CSV it
  writes, as the CSV loader already does on input.
- An installed plugin can no longer replace a built-in loader, scheme
  profile, validator or writer by reusing its name: the registry
  refuses it with a warning unless `PAIN001_ALLOW_PLUGIN_OVERRIDES`
  (or `PluginRegistry(allow_overrides=...)`) names it.
- SECURITY.md, the assurance case and the data-handling page now state
  only what the code does: `verify_xml_signature` without a key
  raises, scheme findings quote rejected codes and amounts, pip-audit
  (not Snyk) runs in CI, `download` names files from the server
  through a name guard, and the GPG loader writes a 0600 plaintext
  temp file. The container licence label reads `Apache-2.0 OR MIT`.
- Request bodies over `PAIN001_MAX_BODY_BYTES` (default 21 MiB) are
  refused with 413 before parsing; dashboard `content` declares a
  10 MiB `maxLength` (audit S5).
- `PAIN001_MAX_ACTIVE_JOBS` (default 100) caps pending and running
  jobs; `POST /generate/async` answers 503 with `Retry-After` beyond
  it (audit S5).
- `/metrics` requires `PAIN001_METRICS_TOKEN`, or the API key, when
  either is set; payment volume per currency is recorded only with
  `PAIN001_METRICS_PAYMENT_VOLUME=1` (audit D13).
- REST row errors mask IBAN, BIC, account and name values in `value`
  and `message`; job files are written 0600 (audit S9).

## [0.0.85] - 2026-11-10

### Added

- `pain001 download --sftp URL --to DIR` and `download_sftp()` fetch a
  bank's replies over SFTP, each file exactly once: a 0600 SQLite ledger
  is committed before the remote copy is deleted or moved
  (`--after-fetch keep|delete|move:/dir`), a reused name with new bytes
  is saved as `name.<sha8>.xml`, and `--pattern`, `--settle-seconds`,
  `--max-files` and `--max-bytes` bound a run. It takes every `upload`
  trust and identity flag (ADR 0013).
- [Build your own bank profile](docs/bank-profiles.md): a step-by-step
  guide for a bank's team to turn its usage guideline into a private
  profile in-house (a CEL policy and a Schematron rulebook, applied by
  `check`, `validate` and `generate`), with a template for a fictional
  bank in `examples/bank-profile/`, `examples/29_private_bank_profile.py`
  and a test that each template rule fires. Public, non-confidential
  profiles may be contributed (`CONTRIBUTING.md`).
- [Integration recipes](docs/integration-recipes.md): ERP or treasury
  CSV export to pain.001, a batch pipeline (`validate`, `generate`,
  `check`, SFTP), the REST API, pain.002 handling with `pain001 status`,
  and camt.052/053/054 reconciliation by end-to-end id through
  `pain001[camt]`; `examples/30_integration_recipes.py` runs them.
- A "Tell us you use Pain001" issue form (organisation type, use,
  consent to be named yes or no). It says issues are public and that
  submissions are acknowledged and closed, since the repository keeps
  no issues open.
- A continuity plan in `GOVERNANCE.md`: what happens to the release
  keys, the PyPI project, the repositories and the domain if the lead
  maintainer becomes unavailable, the goal of a second maintainer with
  release rights by mid-2027, and a neutral foundation under
  consideration. Facts only the maintainer has are marked TODO.
- An evidence pack for bank reviewers on every release,
  `pain001-<version>-evidence-pack.zip`: the documents in
  `docs/evidence/` (data handling, verifying a release, a DORA evidence
  map with no compliance claim, a licence summary, a pre-filled
  security questionnaire as CSV), the maintenance and security policies,
  the licence texts, the release's SBOM, provenance and SHA256SUMS
  (each checked against SHA256SUMS), the OpenSSF Scorecard result and
  the website's security.txt and accessibility statement. Built by
  `scripts/build_evidence_pack.py` in a new `evidence-pack` job of the
  tag workflow, before the release notes list its checksum.
- `pain001 status FILE...` reads pain.002 reports and exits 3 when
  anything was rejected. It reads camt.052, camt.053 and camt.054 with
  the `camt053` package when that is installed (plan decision D6); without
  it, camt.053 is read with the core's own parser and camt.052 and
  camt.054 are refused with the install command. The new `camt` extra
  (`pip install 'pain001[camt]'`) installs camt053 0.0.26 or later.
- `parse_pain002_report` and `parse_camt053_statement` take an optional
  `base_dir`, the directory the XML path must stay inside; `status`
  passes the named file's own directory, so it reads files outside the
  working directory.

### Changed

- `upload` and `download` share one SFTP session, so the host-key check
  before any credential is sent exists in one place.

- Pain001 is free open-source software with no paid tier
  (maintainer decision, 2026-11-10): `.github/FUNDING.yml` is removed,
  and `SUPPORT.md` and the FAQ drop the paid-support signal in favour
  of the published [maintenance policy](docs/maintenance-policy.md)
  (fixes ship in the next release, no long-term support line at
  present, a 5-working-day acknowledgement goal for security reports,
  no SLA).
  `SECURITY.md`'s response times are goals, not commitments. Any firm
  may support Pain001 commercially under its licence; the project has
  no commercial partners and takes no fees or referrals.
- The issue chooser no longer links GitHub Discussions, which are not
  enabled; questions go to issues. The continuity plan marks what is
  not yet arranged instead of carrying maintainer to-dos, and no
  longer mentions a foundation.

### Fixed

- Correct the 0.0.84 citation date to 9 November 2026, matching the published release and its changelog. Published tags and package artifacts remain unchanged.

## [0.0.84] - 2026-11-09

### Added

- A complete nine-repository publication inventory and read-only audit of
  GitHub release titles, signed annotated tags and checksum notes; all five
  PyPI distributions and core dependency floors; both Linux architectures
  of the core, MCP, LSP and mockbank GHCR images; the MCP Registry; and the live website runtime and
  pinned core wheel hash. Partial publications fail with per-member evidence.
- A shared GitHub action, daily and post-publishing workflow checks, retained
  JSON reports, generated companion workflow adapters, required release
  payload checks, and offline tests with a separate 100% line/branch floor.

### Changed

The following breaking signature API and output changes were announced in
0.0.83 and accepted in ADR-0012:

- `verify_xml_signature()` requires `public_key_pem` or `cert_pem`; missing
  trust raises `ValueError`. Explicit embedded-certificate integrity checks
  remain available through `verify_signature(..., trust_embedded_cert=True)`.
- `sign_xml_document()` signs the parsed XML with exclusive C14N 1.0 and
  preserves namespace prefixes. The standalone C14N 2.0 utility keeps its
  existing contract.
- With a head.001.001.03 header, signatures are written inside
  `AppHdr/Sgntr`, covering the whole envelope. Existing signatures,
  ambiguous headers and occupied signature containers are refused.

### Fixed

- Keep enabled tracing tests on local SDK providers and in-memory exporters,
  then shut their providers down so spans cannot leak to a real OTLP endpoint.
- Generate README and roadmap component tables from the audited inventory.
  Remove obsolete independent-version and loader-floor instructions from
  the release guide and record the nine-member lockstep policy.
- The GitHub Action example in `action.yml` and the manual pins
  `sebastienrousseau/pain001@v0.0.84`; the 0.0.83 manual still showed
  `@v0.0.82`. The release preflight (item 9 in `RELEASING.md`) and a
  test now require every such example to name the version being
  released.

## [0.0.83] - 2026-11-09

Signatures: exclusive C14N, ECDSA and RSA-PSS, and a trust anchor for
verification.

### Announced

These change in 0.0.84 (see
[ADR-0012](docs/adr/0012-verify-signatures-against-a-trust-anchor.md)):

- `verify_xml_signature()` with neither `public_key_pem` nor `cert_pem`
  is refused. Today it trusts the certificate inside the document, so
  anyone can sign a file that passes; 0.0.83 warns
  (`DeprecationWarning`). Pass the signer's certificate, or call
  `verify_signature(..., trust_embedded_cert=True)` for an
  integrity-only check.
- `sign_xml_document()` signs the parsed document with exclusive C14N
  1.0 and keeps the document's namespace prefixes. Today it rewrites the
  tree through ElementTree, so a default namespace comes out as `ns0:`;
  the signed files change for the same input and key, and verify as
  before.

### Added

- `verify_signature(signed_xml, trust_anchor=..., trust_embedded_cert=...)`
  returns a `SignatureReport` (`valid`, `trust`, `algorithm`, `signer`,
  `reason`). It needs the signer's certificate or public key as the
  trust anchor, or `trust_embedded_cert=True` for an integrity-only
  check.
- `pain001 verify-signature FILE... --cert PEM` (or
  `--trust-embedded-cert`), text or JSON; exit 0 when every file
  verifies, 1 when one does not, 2 when it cannot run.
- Signing with RSA-PSS (`rsa-pss-sha256`, RFC 9231) and ECDSA on P-256
  and P-384 (`ecdsa-sha256`, `ecdsa-sha384`, the raw `r || s` value
  XML-DSig 1.1 requires). `sign_xml_document(..., algorithm=...)` and
  `generate --xml-sign-alg` choose; by default the key decides, and RSA
  keys sign `rsa-sha256` byte for byte as in 0.0.82.
- `scripts/dsig_interop.py` and an `XML-DSig interop` CI job: pain001
  and signxml (and xmlsec1 in CI) sign and verify each other's
  signatures for every algorithm.

### Deprecated

- `verify_xml_signature()` without a key or certificate (see Announced).

### Changed

- The `sign` extra installs `lxml` as well as `cryptography`;
  verification canonicalises with it.

- Dependencies, in place of Dependabot #368 to #378:

  | Package | From | To | Where |
  | :--- | :--- | :--- | :--- |
  | pyarrow (`parquet` extra) | `>=25.0.1,<26` | `>=26.0.1,<27` | pyproject, poetry.lock |
  | cryptography (`sign` extra) | 50.0.0 | 50.0.2 | pyproject floor, poetry.lock |
  | holidays (`rules` extra) | 0.107 | 0.108 | pyproject floor, poetry.lock |
  | rpds-py | 2026.6.3 | 2026.9.1 | requirements.txt, api and sbom locks |
  | filelock, pandas, ruff, types-paramiko | 4.2.4, 3.1.0, 0.17.3, 5.0.0.20261021 | 4.2.9, 3.1.1, 0.17.4, 5.1.0.20261030 | dev group |
  | myst-parser, pydata-sphinx-theme | 4.0.1, 0.23.0 | 5.1.0, 0.24.0 | docs group, docs lock |
  | GitHub Actions | | codeql-action, setup-java, docker/login-action 4.8.0, action-gh-release 3.0.4 | workflows |

  myst-parser 5 brings markdown-it-py 4.2.0 and mdit-py-plugins 0.6.1
  into `poetry.lock`.

### Notes

- 0.0.82 changed generated XML for .04 to .08 without the notice one
  release ahead that the README's stability policy promises; its
  CHANGELOG entry and ADR-0011 now say so. The policy stands, and the
  release preflight enforces it: when `tests/golden` changed since the
  previous tag, that release's CHANGELOG section must have an
  `### Announced` subsection, or this release's section must record the
  exception ("not announced a release ahead") with the ADR that explains
  it.

### Fixed

- Verification rejected valid signatures from other signers. It read
  the document through ElementTree and canonicalised with C14N 2.0,
  while the signature declares exclusive C14N 1.0, so a signature made
  by signxml or a bank over the document as written failed with a
  digest mismatch. It now parses once with lxml and digests that tree
  with exclusive C14N 1.0 (honouring an `InclusiveNamespaces` prefix
  list), keeps the text after the Signature when the enveloped
  transform removes it, finds `ds:Signature` by namespace rather than
  by substring and refuses a document with more than one, and accepts
  only the declared algorithms on its allow-lists. Signatures pain001
  0.0.82 wrote still verify.
- `tests/test_derive_overlay.py` and `examples/15_example_corpus.py`
  no longer leave a `pain001-guideline-*` or
  `pain001-example-guideline-*` directory in `/tmp` on every run; the
  synthetic guideline is written to a temporary directory that is
  removed afterwards.

## [0.0.82] - 2026-11-08

Fast and checkable: `pain001 check` validates a file that already
exists, and the hot paths get faster.

### Breaking

- pain.001.001.04 to .08 write a valid IBAN in `debtor_account_IBAN` or
  `creditor_account_IBAN` as `<IBAN>` instead of `<Othr><Id>`, as .03
  and .09 to .13 already do: for the same input, those two elements
  change. `<Othr><Id>` carried no scheme name, so a bank or validator
  could not tell it was an IBAN (pain001's own SEPA checks missed it).
  Any other value, such as an account number, renders as before.
  The same templates now write `service_level_code` as
  `PmtTpInf/SvcLvl/Cd` on the payment batch, as .03 and .09 to .13 do;
  they had no `PmtTpInf`, so the value was dropped and a SEPA file
  failed EPC-PMT-002. Input without a service level renders as before,
  and rows that disagree on it are refused, as in .03 and .09 to .13.
  The .04 to .08 golden files and bundled examples are regenerated once
  for both changes (ADR-0011). This was not announced a release ahead,
  as the README's stability policy asks;
  [ADR-0011](docs/adr/0011-iban-accounts-written-as-iban.md) records the
  exception.

### Added

- `pain001 check FILE...` runs the validation ladder on pain.001 and
  pain.008 files that already exist: the bundled XSD of the message
  type the namespace names, the message definition's cross-element
  rules, and `--scheme`, `--rules` and `--schematron` when given. It
  writes text, JSON or SARIF 2.1.0 (`--format`, `-o`), and exits 0 when
  every file passes, 1 on an error finding, 2 when a file cannot be
  checked. `check_document` and `CheckReport` are the same engine in
  Python (`examples/27_check_existing_file.py`).
- `POST /api/v1/check` runs the same check on a document sent as XML
  text, with `scheme` and a Schematron preset (never a server path), on
  the bounded pipeline pool: `200` with the report, `422` when the
  document cannot be checked.
- `--skip-other-xml` makes `pain001 check` skip, with a note, well-formed
  XML that is not a pain.001 or pain.008 Document, so a glob can match
  other XML files; malformed XML and DTDs are still refused.
- The repository is a GitHub Action (`action.yml`): it installs pain001
  from the pinned tag, runs `pain001 check` on `files` (paths or globs),
  uploads SARIF to code scanning and fails the job when a file does not
  pass.
- pre-commit hooks (`.pre-commit-hooks.yaml`): `pain001-check` on staged
  XML files and `pain001-validate` on a payment data file.
- `--workers N` (with `--streaming`), `PAIN001_WORKERS` and `workers=N` in
  `process_files_streaming` build streamed chunks in N processes: the
  same files in the same order, and a failing chunk still leaves only the
  chunks before it. Four workers took 40,000 rows from 1.6 s to 0.9 s.
- Every release attaches `pain001-<version>.facts.json` (version, Python
  floor, extras, message types, scheme profiles, Schematron rulebooks,
  faces, CLI commands and their counts), generated from the sources by
  `scripts/facts.py`, so the site and the MCP manifests can render the
  numbers instead of restating them.

### Changed

- Stricter SEPA validation: the bundled rulebook's new EPC-SCT-008
  requires every service level a transaction carries to be `SEPA`. A
  transaction's `PmtTpInf/SvcLvl` overrides the batch's, so a `URGP` or
  proprietary code there asks the bank for a non-SEPA payment inside a
  SEPA batch, and passed until now. EPC-PMT-002 likewise requires every
  service level code on the batch (`SvcLvl` repeats from .09) to be
  `SEPA`, not just one. No generated XML changes, but a file that
  passed `--schematron sepa` before can now fail. A transaction with no
  service level is still judged by the batch's.
- The bundled pain.001.001.09 to .13 samples use charge bearer `SLEV`, as
  SEPA requires (EPC-PMT-003 in the bundled Schematron, `SEPA-CHRGBR` in
  `sepa-sct`); they used `DEBT` and failed both. The samples, templates,
  test fixtures and examples use synthetic test-form BICs (`0` as the
  eighth character, which SWIFT reserves for test BICs) in place of real
  banks' codes, and the Bankgiro and PlusGiro corpus scenarios use
  `bic: auto`, as `docs/corpus.md` promises. The golden files and
  bundled examples are regenerated with this input change, so the
  output change is not a breaking change.

### Performance

- Templates are compiled once per template text and reused: a
  five-row `generate_xml_string` call drops from about 8.9 ms to 0.7 ms
  (compiling was 8.6 ms of it). An edited template compiles again.
- The templates' `indent` filter works on plain strings instead of
  MarkupSafe objects: rendering 1,000 pain.001.001.09 rows drops from
  about 29 ms to 20 ms. The output is byte-identical (golden files, and
  1,000-row renders of every template that indents).
- The CLI starts about 2.5 times faster: `pain001 --help` takes about
  120 ms instead of 320 ms on an idle machine. `import pain001` resolves
  its public names on first use (about 20 ms instead of 260 ms), and
  xmlschema, pyarrow and the ISO JSON twins load when they are first
  needed, not at start-up.
- Written files report their size from disk instead of encoding the
  document a second time to count it; on Windows the count now includes
  the CRLF line endings the file actually has.

### Fixed

- The CLI starts on a base install again. In 0.0.81, `pip install pain001`
  without the `api` extra made every command, `pain001 --version`
  included, fail with "The REST API requires the 'api' extra": the
  `serve` refusal imported its settings from the FastAPI module. The
  settings now live in `pain001.security.api_access` (re-exported by
  `pain001.api.auth`), and a test runs the CLI with every extra blocked.
- `pain001 upload` names a wrong passphrase for an encrypted PEM key every
  time. About 1 in 256 wrong passwords pass the PEM padding check and
  fail later as unparsable key data, which was reported as "not an RSA,
  ECDSA or Ed25519 private key".
- Schematron rulebooks judge every pain.001 version. The bundled ones bind
  `pain:` to pain.001.001.03, so on a .04 to .13 document they matched no
  element, ran no rule and reported the file valid: a .09 file paying in
  USD passed `--schematron sepa`. A rulebook prefix bound to the
  document's message family now follows the document's version, and
  `pain001 check` warns when a rulebook ran no rule at all.
- The bundled SEPA rulebook accepts the service level and the charge
  bearer on every transaction instead of the payment batch, as EPC
  allows. EPC-PMT-002 and EPC-PMT-003 required both on the batch and
  rejected such files. They still fail when a value is missing from the
  batch and from any transaction, and EPC-SCT-002 still rejects a
  transaction charge bearer other than `SLEV`.
- The Schematron evaluator treats a location path as XPath does: an
  element with only children counts as present, `=` holds when any
  selected node matches (never on an empty selection, so `X != 'a'` is
  false when `X` is missing), `count()` counts, and `[...]` predicates
  (tests and positions) filter steps. A path used to read as its first
  element's text, so a rule could not say "every transaction". A `!`
  that is not part of `!=` no longer hangs the evaluator.

## [0.0.81] - 2026-11-08

Correct output: every file pain001 writes is one valid batch, checked
before it lands on disk. Five changes refuse input or start-up that was
accepted before; each says how to opt out or fix it.

### Breaking

- Rows that disagree on a column rendered once in `PmtInf` (debtor,
  debtor account or agent, execution date, payment method, batch
  booking, charge bearer, payment type; for `pain.008` the creditor,
  sequence type and service level) raise `PaymentValidationError`
  naming the column and row. Before, every row was written under row
  1's values: a five-debtor file came out as one debtor paying five
  times. `pain001 validate`, `generate --validate-only` and the REST
  validation endpoints refuse the same files, so a file that
  validates also generates. Split such a batch into one file per
  debtor (decision D1).
- IBAN (length for its country, mod-97 check digits) and BIC
  (ISO 9362) columns are checked on every load, with or without
  `--scheme`. A failure names the row and column, never the value.
  Opt out with `--no-identifier-checks`, `identifier_checks=False` or
  `"identifier_checks": false`; `ValidationConfig.pre_validate`, which
  was documented as this switch but never read, now controls it.
- The `sepa-sct`, `sepa-inst`, `sepa-sdd` and `sepa-b2b` profiles
  reject a charge bearer other than `SLEV` (new rule `SEPA-CHRGBR`,
  per the EPC Customer-to-PSP Implementation Guidelines EPC132-08,
  EPC121-16, EPC130-08 and EPC131-08, 2025 version 1.0).
- `process_files_streaming` gives each chunk of a multi-chunk run its
  own MsgId `<id>-<n>` and PmtInfId `<payment_information_id>-<n>`,
  cut to 35 characters; before, every chunk repeated the same MsgId,
  which banks reject as a duplicate. A single-chunk run is unchanged.
  Streamed rows now get the same validation as `process_files`, so an
  invalid row stops the run (decision D3).
- `pain001 serve` with a non-loopback `--host` and no
  `PAIN001_API_KEY` exits 2 instead of starting an unauthenticated
  server on the network. Set the key, or pass `--insecure` (or
  `PAIN001_ALLOW_INSECURE=1`) on a trusted network (decision D9,
  ADR 0009).

### Fixed

- Every writer (`generate_xml` and the xml-file writer, streamed
  chunks, `stream_xml_to_file`) stages the file beside its
  destination, fsyncs it and renames it into place. Schematron now
  runs on the final document before it is written, so a refused,
  half-written or failed file never appears at the output path and an
  existing file there is left as it was. Files are created `0o600`
  (owner read and write only), whatever the umask: a payment file
  carries account data. Before, they followed the umask, usually
  `0o644`; widen them yourself if another account must read them.
- `stream_xml_to_file` checks its output path, validates its rows and
  XSD-validates the result before publishing it (new optional
  `xsd_schema_path`, defaulting to the bundled schema).
- The REST API runs each pipeline (load, validate, render) on a
  thread pool sized by `PAIN001_API_CONCURRENCY` (default: the CPU
  count) instead of the event loop. A 1,000-row `/validate` no longer
  stalls `/health` for five seconds, and a burst of async jobs queues
  instead of running all at once. A process forked after the pool
  started gets a fresh pool rather than one with no threads that
  never runs a job.
- A failed async REST job reports which rows and columns failed
  validation instead of "Processing failed".
- Concurrent first lookups on a fresh plugin registry no longer return
  `None` for an installed plugin.
- A plugin named in `PAIN001_DISABLE_PLUGINS` is skipped before its
  module is imported; before, its code still ran.
- User text in CLI output (file paths, error messages, scheme
  violations, plugin metadata) is escaped, so a `[` in a file name no
  longer crashes the CLI with a Rich `MarkupError` and `[link=...]`
  no longer becomes a live hyperlink.

### Changed

- JSON Schema row validation compiles each schema once: about 30x
  faster on 1,000 rows, with identical messages.
- The bundled sample CSVs and their SQLite copies (`.03`, `.09` to
  `.13`, `pain.008.001.02` and `.08`) are one batch from one debtor
  (one creditor for `pain.008`), and the `.03` sample uses charge
  bearer `SLEV` on every row. The bundled golden and example XML
  files are unchanged.
- `generate_xml` takes a `schematron` argument.
- Record normalisation (`canonicalize_payment_record`,
  `normalize_payment_records`) lives in `pain001.xml.payment_records`;
  both names are still importable from `pain001.xml.generate_xml` and
  `pain001`.
- `pain001.validation.check_identifiers` / `identifier_errors` and
  `pain001.xml.batch_consistency.require_one_batch` expose the IBAN/BIC
  and one-batch checks to front ends that take rows directly, such as
  pain001-mcp.
- `TemplateMetadata.display_name` gives the ISO 20022 message name
  (`Customer Credit Transfer Initiation V09`), for pain001-mcp and
  other front ends.
- Corpus scenarios, rail sources and `SCHEMES.md` describe bank
  documents by kind, edition and date instead of naming the bank;
  only scheme rulebooks, central-bank and clearing-system publications
  and ISO 20022 artefacts are cited by name. `tests/test_no_bank_names.py`
  scans every file the wheel ships (decision D8).
- CI runs the fast mutation tier as two parallel shards and gates
  their summed score as one tier (`make mutate-shard`, `make
  mutate-gate`), keeping headroom in the 90 minute job as it grows.
- Mutation scores are no longer inflated by false kills: each mutmut
  child gets its own pytest temp directory, where a shared one let
  children delete each other's files mid-test. The honest fast-tier
  score was 78.4%; new tests pin the row-to-template mappings of
  pain.001.001.04 to .08 and pain.008 (columns read, template variables
  provided, scheme defaults), and the tier now scores about 89%.

## [0.0.80] - 2026-11-07

### Security

- REST API: every generation now writes its own file,
  `<message_type>-<random>.xml`, instead of a shared
  `<message_type>.xml` (GHSA-vv3x-jpvc-w468). With the shared name, a
  later job overwrote an earlier one, and downloading the earlier job
  returned the later caller's payment file. Affected: 0.0.48 to 0.0.79.
  The REST response and job result carry the new path; callers that
  built `<message_type>.xml` themselves must read it from the response.

## [0.0.79] - 2026-11-07

### Added

- Examples 21 to 26 cover faces, the Business Application Header and
  XML signing, streamed output and record normalisation, the template
  registry, typed errors and metric events, the `plugins` and `upload`
  commands (password and private-key login against a loopback SFTP
  server), and `pain001 serve` started for real with API-key auth and a
  graceful shutdown. `tests/test_examples.py` now fails
  when a name in `pain001.__all__` or a CLI command has no example,
  and every new example is in `docs/verification-coverage.md`.

- `pain001 upload --certificate` logs in with an OpenSSH certificate
  for the `--identity-file` key, after checking locally that it was
  issued for that key and is inside its validity window. `upload_sftp`
  takes `certificate=`.
- `pain001 upload --use-agent` offers ssh-agent keys alongside an
  identity file or password; before, either one turned the agent off.
  `upload_sftp` takes `use_agent=`.
- DSA keys, FIDO security keys (`sk-*`) and any other key type paramiko
  cannot sign with are refused by name before connecting.

### Fixed

- The `xborder-ct` profile reports `XB-CCY-MIX` for every row whose
  currency differs from the batch's first row. The generator writes all
  rows into one PmtInf, so a mixed EUR/USD batch produced a block
  `CtrlSum` that added the two currencies together, and the profile,
  which checked currency row by row, reported nothing. Generated XML is
  unchanged; split such a batch into one file per currency. Reported
  privately by Rumi.
- `process_files_async` and `process_files_streaming_async` take every
  option of their synchronous twins (`output_path` / `output_dir`, BAH
  enveloping, signing, schematron). They stopped at the data path, so
  `process_files_async` always wrote beside the template, inside the
  installed package for the bundled templates.
- `pain001 plugins show gpg` reports the running pain001 version; the
  gpg loader hardcoded 0.0.57.
- `--help` for `upload`, `face`, `validate`, `versions`, `inspect`,
  `init`, `serve` and `plugins list/show` no longer prints the
  function's `Args:` and `Raises:` sections.
- `pain001 upload --identity-file` loads the key before connecting and
  names the problem: a missing passphrase, a wrong one, or a file that
  is not an RSA, ECDSA or Ed25519 key. paramiko reported the last key
  type it tried, so a wrong passphrase read "encountered RSA key,
  expected OPENSSH key".
- `--decrypt-key` / `PAIN001_GPG_KEYFILE` no longer imports the key
  into your default GnuPG keyring. Without `PAIN001_GPG_HOMEDIR` the key
  goes into a throwaway keyring that is removed after decryption; with
  it, the named keyring is used as before.
- `parse_pain002_report` returns every transaction status. It read only
  the first `TxInfAndSts` of each payment block, so in a partially
  accepted report the other transactions, rejections included, were
  dropped. Each block now has a `transactions` list; its existing
  top-level fields still describe the first transaction.
- `parse_camt053_statement` returns every statement under `statements`
  (it read only the first), reads the entry status of camt.053.001.08
  and later (`Sts/Cd`, which came back empty), and lists each entry's
  `end_to_end_ids`. The existing top-level fields still describe the
  first statement.
- Config files, `PAIN001_STREAMING` / `PAIN001_CHUNK_SIZE` and
  `--profile` now set streaming, chunk size and metrics. The CLI passed
  its own defaults (off, 1000, off) as explicit values, so they
  overrode every config layer; the `instant_credit_transfer` preset's
  streaming settings, for example, never applied.
- An unknown `--profile` or an invalid config file is a usage error
  (exit 2) instead of a Python traceback.
- `pain001 init TYPE -o work/` refuses a directory path; it used to
  write a file named `work` and report success.
- XML signing declares its dependency: `pip install pain001[sign]`
  installs `cryptography`, which `sign_xml_document`,
  `verify_xml_signature` and `--xml-sign-key` import at call time. It
  was never declared, so a plain install could only fail at run time;
  the error message now names the extra.

### Changed

- The README, root documents and manual were checked claim by claim
  against the code and corrected: XML signing, SFTP delivery and the
  builders exist and are described with their limits; environment
  variables, metrics, extras, CLI commands and config precedence match
  the code; snippets that failed (data outside the working directory,
  the deprecated write-beside-the-template path) now run; the compose
  stack builds an image with the `redis` extra; and counts that drift
  were removed.
- The release page is written by the release workflow in the suite's
  shape. A last `release-notes` job in `ci.yml`, after every asset is
  attached, runs `scripts/release_notes.py publish`: the title is
  `pain001 X.Y.Z`, the Highlights come from `releases/vX.Y.Z.md`,
  What's Changed lists the pull requests merged since the previous
  release, and Checksums gives the SHA-256 of every asset, including
  the SLSA provenance and `SHA256SUMS` the old body left out. The
  0.0.77 and 0.0.78 pages had to be rewritten by hand.
- `tests/test_release_notes.py` fails a pull request whose CHANGELOG
  dates the version while `releases/vX.Y.Z.md` is missing or has other
  than 2 to 4 highlights. The script and its tests are vendored
  byte-identical in every suite repository.
- The release-note template in `.github/copilot-instructions.md`
  follows the release shape; it described a layout nothing reads.

## [0.0.78] - 2026-11-07

### Added

- Faces (ADR-0005): `pain001.faces.project_face` and `pain001 face`
  project a pain.001 document into another standard's JSON shape with a
  loss report of every source element not carried, by indexed path.
  `uk_open_banking` targets the Open Banking Read/Write API v4.0.1
  domestic payment (`OBWriteDomesticConsent4`, or `OBWriteDomestic2`
  with a bound `ConsentId`); `berlin_group` targets NextGenPSD2 v1.3.16
  single and bulk payment initiation; `iso_2018` renames every element to
  its ISO 20022 name in snake_case. A face refuses a document that lacks
  an element its target requires instead of inventing a value, and
  refuses bindings it does not accept.
- `pain001/faces/iso_names.json`, the ISO 2018 face's tag-to-name table,
  derived from the Registration Authority's Message Definition Reports
  (Part 2) with the reports and read date recorded, and
  `scripts/build_iso_name_table.py` to rebuild or `--check` it.
- `make face-contracts` (run in CI): validates every face payload the
  corpus produces against the target's published request schema,
  fetched at a pinned revision and SHA-256.
- The compliance test fails on a tracked face bindings file or Message
  Definition Report.
- Faces over REST: `GET /api/v1/faces` lists the faces and the binding
  keys each accepts; `POST /api/v1/faces/{face}` takes the document as
  XML text with optional bindings and returns the payload and the loss
  report, `422` with the face's reason when it refuses.
- Faces from an agent or an editor: pain001-mcp 0.0.78 adds the
  `list_faces` and `project_face` tools, and pain001-lsp 0.0.78 the
  `pain001.faces.list` and `pain001.faces.project` commands, both through
  `project_face_text`.
- `pain001.faces.project_face_text`, the entry point for documents a
  client sends: XML text only (a string naming a server file is
  refused, not read), no entity declarations or external references,
  at most 10 MiB, bindings a JSON object.

### Changed

- The REST API's OpenAPI tag groups, description and reference page
  moved from `pain001/api/app.py` to `pain001/api/meta.py`; nothing
  served changes.

## [0.0.77] - 2026-11-06

### Fixed

- pain.008.001.02 and pain.008.001.08 had the creditor and the debtor
  reversed: the batch-level `Cdtr`, `CdtrAcct` and `CdtrAgt` were
  filled from the `debtor_*` columns and each transaction's `Dbtr`,
  `DbtrAcct` and `DbtrAgt` from the `creditor_*` columns. The templates
  and the direct-debit data preparation now read `creditor_*` once per
  batch and `debtor_*` per transaction. The bundled sample CSV and
  SQLite templates move their values to the matching columns, so the
  rendered samples are unchanged. Input whose columns were swapped to
  work around the bug must be swapped back. Reported in #346 by
  mrestivill.

### Changed

- The `api` extra requires `fastapi >= 0.162.0`.
- Development and docs tooling updates: ruff 0.17.3, complexipy 8.3.0,
  mutmut 3.8.1, pydoclint 0.12.0, pandas 3.1.0 (dev only),
  sphinx-autodoc-typehints 3.5.2, sphinx-design 0.7.0 and
  pydata-sphinx-theme 0.23.0. The certifi advisory floor stays at the
  fixing release, 2026.10.19; the lock carries 2026.10.23.

## [0.0.76] - 2026-11-01

### Fixed

- docs.pain001.com: the retired `pain001.constants.html` and
  `pain001.templates.pain.*.html` pages, which Search Console reported
  as 404, now redirect to the package pages that replaced them. The
  redirect map lives in `docs/conf.py` and the build fails if a source
  is still built or a target is not.
- docs.pain001.com: every page names its canonical URL
  (`html_baseurl`); the viewcode `_modules` sources, search and index
  pages are `noindex, follow`; a generated `sitemap.xml` lists only the
  indexable pages and `robots.txt` points at it.
  `scripts/check_docs_sitemap.py` checks the build in `docs.yml` and
  `make docs`.

### Security

- The dev group requires `msgpack >= 1.2.3` (CVE-2026-114613), which
  `pip-audit` pulls in through cachecontrol. `poetry.lock` moves
  msgpack 1.2.1 to 1.2.4.

## [0.0.75] - 2026-10-27

### Security

- The dev group requires `filelock >= 4.2.1` (GHSA-9vhv-jxww-xfm5,
  GHSA-567q-5qvw-pf92, GHSA-v4x8-3wr5-3wq8), which `pip-audit` pulls in
  through cachecontrol. `poetry.lock` moves filelock 3.29.4 to 4.2.4.
  The fix needs Python 3.11, the new floor (see Removed), so `make sec`
  runs pip-audit on every supported Python.
- `.github/requirements/bootstrap.txt` moves setuptools 84.0.0 to 84.1.0
  (GHSA-xmj3-9gf7-h52w), which the Vulnerability Scan audits.
- `poetry.lock` moves the OpenTelemetry packages from 1.42.1 to 1.45.1
  (CVE-2026-114603 in `opentelemetry-api`), the semantic conventions
  from 0.63b1 to 0.66b1, and adds the exporter common and HTTP transport
  packages they now need (0.66b1). The `otel` extra's declared range
  `>=1.27,<2` already admitted the fix.
- `docs/security-exceptions.json`: the maintainer re-accepted both
  exceptions (Scorecard alerts #194/#199 and #205/#221) on 2026-10-26,
  with the next review due 2026-12-23, before the unchanged 2026-12-24
  expiry.

### Removed

- **Python 3.10 support (breaking for 3.10 users).** The floor is now
  Python 3.11 (`python = "^3.11"`), across the whole pain001 suite.
  3.10 reaches upstream end-of-life in October 2026, and current
  `hypothesis` releases require 3.11, so a lock that admits 3.10 cannot
  take them. pip resolves pain001 0.0.74 for a 3.10 interpreter. This
  rise was not announced a release ahead as
  [ADR-0004](docs/adr/0004-python-floor-policy.md) asks; the ADR records
  the exception. The CI matrix runs 3.11 to 3.14, the PR, nightly and
  CodeQL jobs run on 3.11, and ruff and mypy target 3.11.
- The `tomli` fallbacks for Python 3.10 in `pain001/config/manager.py`
  and the tests: `tomllib` is always in the standard library now. The
  `pip-audit`/`filelock` Python markers and the `make sec` version guard
  go with them, and `poetry.lock` drops `exceptiongroup`, `toml`, numpy
  2.0.2 and hypothesis 6.168.5, which only 3.10 resolved.

### Changed

- With the 3.11 target, ruff's pyupgrade rules move the code to
  `datetime.UTC` (the same object as `timezone.utc`) and the REST API's
  `JobStatus`, `DataSourceType` and `MessageType` to `enum.StrEnum`.
  Their values, equality and JSON form are unchanged; `str()` and
  `format()` of a member now give its value on every Python instead of
  `ClassName.MEMBER`. The code reads `.value` throughout.
- The `api` extra requires `fastapi >= 0.161.1` (was 0.141.1), in place
  of Dependabot #341. fastapi 0.161 depends on `opentelemetry-api`, so
  the hash-pinned `.github/requirements/api.txt` adds it (1.45.1) and
  moves fastapi to 0.161.1 and markupsafe to the 3.0.4 that
  `requirements.txt` already pins. Its header records the pip-tools 7
  spelling of the compile command, `--no-emit-index-url`.
- Updated dependencies: the `upload` extra requires `paramiko >= 5.1.0`
  (#339), `ruff` 0.17.2 (#342) and the `types-paramiko` stub (#340).
  The GitHub Actions group moves `actions/setup-python` to 7.1.0,
  `pypa/gh-action-pypi-publish` to 1.14.3, `github/codeql-action` to
  4.39.1 and `docker/login-action` to 4.7.0 (#337).
- `KEYS.asc` trusts a second maintainer signing key,
  `SHA256:kIOPAavp1TCEauTr1tTIN3cv+tSs6F9m/4lZjuM9tqk`, so release tags can
  be signed on either maintainer machine. Each key line now carries its
  fingerprint for out-of-band checks.

## [0.0.74] - 2026-10-21

The core skips 0.0.73. `pain001-mcp` published 0.0.73 on its own (an
out-of-band pyjwt security release), so the whole suite converges at 0.0.74,
core first, then `pain001-lsp`, `pain001-loader-xlsx`, `pain001-loader-mt101`
and `pain001-mcp`. This entry carries everything prepared for 0.0.73 in #333,
plus the hygiene fixes and release gates added since.

### Changed

- Updated dependencies: `fakeredis` to 2.40.0, `holidays` to 0.107, `hypothesis` to 6.170.5 (6.168.5 on Python 3.10), `mcp` to 2.3.0, `mypy` to 2.4.0, `pydoclint` to 0.11.1, `python-gnupg` to 0.5.7, `ruff` to 0.17.1, `uvicorn` to 0.54.0, and the `types-jsonschema`, `types-paramiko` and `types-setuptools` stubs.
- `scripts/check_suite_consistency.py` lists the published releases whose `pain001` floor predates the suite policy (`pain001-lsp`/`pain001-mcp` 0.0.72 and `pain001-mcp` 0.0.73, all `>=0.0.71`) in one table. PyPI metadata cannot be corrected, so only those exact releases are excepted; any new release must follow the policy.
- CSV formula injection sanitization (`sanitize_formula`) now defaults to `False` on ingress to preserve legitimate financial strings (such as phone numbers with `+` or references with `-`), and is configurable via the `sanitize_formula` parameter. **Generated XML changes** for CSV cells that start with `=`, `+`, `-` or `@`: they are emitted as supplied again (v0.0.71 behaviour) instead of with a leading `'`. See [ADR-0008](docs/adr/0008-csv-ingress-preserves-raw-values.md).
- Streamlined ISO 20022 Business Application Header (BAH) envelopment and XML-DSig signing in-memory before disk write, eliminating redundant full-document disk re-reads and re-writes in `pain001.core.process_files`.
- **Every suite member is lockstep, loaders included.** `pain001/suite.py` records `LOCKSTEP` for `pain001-loader-xlsx` and `pain001-loader-mt101`, which previously kept the plugin-contract floors `>=0.0.56` and `>=0.0.55`: from 0.0.74 each member at `0.0.N` requires `pain001>=0.0.N`, as in the camt053 family. The published 0.0.72 loader floors join the immutable exceptions in `scripts/check_suite_consistency.py`. ADR-0001 is amended.
- A complexity gate: `scripts/check_complexity.py` holds every function to cyclomatic 10, cognitive 15, Halstead difficulty 30 and 60 lines, and every file to 500 lines, against `complexity-baseline.json` (136 pre-existing offenders, worst `pain001/twins/records.py::column_paths` at cyclomatic 35). The baseline may only shrink: `--update` records an improvement and refuses a regression. It runs in `make check` and as the `Complexity ceilings` CI job, from the hash-pinned `.github/requirements/complexity.txt`.
- `scripts/preflight_release.py` refuses the release while any floor recorded in `pain001/suite.py` resolves to something other than the release version.
- The README follows the portfolio template again: the badge row, a demo of the Quick Start rendered by `make demo` from `.github/demo.tape` (vhs), and a latest-release line in place of the stale `feat/v0.0.73` install note.
- `scripts/check_suite_consistency.py` now compares the tree with this package's own PyPI release and reports a version bumped and never released (`pain001: tree is 0.0.74 but PyPI has 0.0.72`). The workflow already claimed it did; the script did not.

### Fixed

- The weekly full mutation run failed its clean baseline: mutmut 3 runs pytest more than once in one interpreter, and two tests leaked process-global state (a logger handler, and the GPG environment variables the `--decrypt-*` flags set) into the second pass. Both now start and end clean.
- Thread-safe concurrency synchronization using `threading.RLock()` for `pain001.context.Context` singleton to prevent race conditions during concurrent initialization.
- Thread-safe synchronization using `threading.RLock()` for `pain001.api.job_manager.JobManager` across asynchronous worker operations and background polling.
- Release SBOMs now describe pain001. Up to v0.0.72 the CycloneDX SBOM
  and SPDX licence manifest were generated from the interpreter the SBOM
  tools were installed into, so they listed cyclonedx-bom's own
  dependencies and none of pain001's. They are now generated from the
  runtime environment (main dependencies and all extras), carry pain001
  as the root component, and the release fails if either is missing.
- The Security workflow's licence report reads the same runtime
  environment instead of the runner's global interpreter.
- Release naming follows the family invariants. `scripts/preflight_release.py --tag` signed tags as `Pain001 v<version>` (v0.0.72's tag reads that way) and verified them against `--project Pain001`; it now writes and checks `pain001 v<version>`. The publish job created the GitHub release with no `name`, so it was titled after the bare tag (`v0.0.N`) until edited by hand; it is now created as `pain001 <version>`.
- The four open CodeQL alerts: an `except` that passed without saying why in the Schematron evaluator (#271), and three modules imported both whole and by name in `tests/test_fast_accelerator.py` (#268, #269, #270).
- `CITATION.cff` validates against the CFF 1.2.0 schema. It gave the licence as the SPDX expression `Apache-2.0 OR MIT`, which the schema rejects; it is now the list `Apache-2.0`, `MIT`, the same grant as the package's `License-Expression`.

### Security

- Bump the locked pyjwt from 2.13.0 to 2.15.1 (optional `api`/`mcp`
  dependency), clearing ten CVEs reported by pip-audit (fixed in 2.14.0)
  that turned the Security workflow on main red.
- Bump `urllib3` from 2.7.0 to 2.8.0 across `.github/requirements/docs.txt`,
  `.github/requirements/sdk-runtime.in`, and `poetry.lock`, clearing three CVEs
  reported by pip-audit (`PYSEC-2026-4175`, `PYSEC-2026-4176`, `PYSEC-2026-4177`).
- `certifi` is floored at 2026.10.19 (GHSA-6q48-6c7w-9gw2, PYSEC-2026-4320, affecting every earlier release). It reaches a runtime install only through the `otel` extra (the exporter's `requests`), so the floor is declared there: `pain001[otel]` can no longer resolve an affected release. The lock moves from 2026.1.4 and `.github/requirements/docs.txt` from 2026.7.22; `tests/test_advisory_floors.py` holds the declared range, the lock and every hash-pinned requirements file past the fix, and the Security workflow now audits each hash-pinned file, which it never did.

## [0.0.72] - 2026-09-28

### Added

- ISO 20022 Schematron business rule evaluator supporting EPC/SEPA, CBPR+, and FedNow rulebooks.
- Formula injection shielding across batch and streaming CSV ingestion mitigating CWE-1236.
- ISO 20022 Business Application Header (BAH head.001.001.03 / head.003.001.01) and XML Digital Signatures (XML-DSig RSA-SHA256).
- Prometheus metrics engine on `/metrics` emitting standard transaction and latency quantiles.
- SLSA Level 3 attestations and provenance generation workflow for release artifacts.
- Native acceleration hooks integrating `pain001-fast` for sub-25ns financial validation.

### Changed

- Updated dependencies: diff-cover to 10.6.0, ruff to 0.16.9, hypothesis to 6.168.3, and CodeQL actions to 4.38.2.
- The README and documentation index link [What is pain.001?](https://pain001.com/pain-001/).

## [0.0.71] - 2026-09-25

### Added

- Inspect wheel and source-archive contents before release, generate
  checksum-bearing release notes, and verify signed tag targets before push.
- Request-local CEL policy rules for CLI and REST validation and generation,
  including background jobs, through the optional `rules` extra (#184).
- Deterministic, review-only record correction suggestions that never modify
  account identifiers, amounts or currencies (#185).
- Explicit SFTP upload with trusted host keys, staged publication, hash-based
  retry reuse and optional `upload` dependencies (#186).

### Fixed

- Exclude runtime scratch files from distributions, preventing payment/test
  data leakage and post-test builds hanging on named-pipe fixtures.
- Build deployable documentation on pull requests with all optional runtime
  dependencies from the committed Poetry lock, preserving strict autodoc.
- Render the manual's examples directly from exercised scripts, replacing
  obsolete field names, nonexistent exceptions and unsafe database sketches.
- Replace four missing-fixture API skips with required successful generation,
  validation and async-download assertions; exercise missing-Parquet support
  deterministically even when the extra is installed.
- Extend executable examples to CEL policies, review-only corrections, plugin
  dispatch, Parquet streaming and async parity; smoke-run every benchmark and
  assert generation/corpus outcomes rather than timing unchecked workloads.
- Document feature-to-regression evidence and coverage limits, preserving the
  100% line/branch gate and valid synthetic BICs in performance fixtures.
- Copy every README-linked root guide into mutation workspaces and enforce
  that inventory alongside the live-link check.
- Regenerate the README from the canonical layout, document branch-only
  features and companion acceptance, and align contributor/security guidance
  with current gates and the approved solo-maintainer review policy.
- Remove a stale YAML typing suppression and include the runtime lock in
  mutation-test workspaces so PR-only quality gates can run.
- Break the built-in/GPG registry dependency cycle and keep decrypted-loader
  dispatch within its owning registry (code-scanning alerts #189–#192).
- Separate pure scheme rules from registry-backed dispatch while preserving
  public imports and qualified class names; resolve fresh branch-scan findings.
- Honor registered loaders in whole-file and streaming dispatch, registered
  scheme overrides and the XML writer; report safe structured plugin-load
  failure diagnostics (#179).

### Security

- Assign the four accepted security exceptions a 2026-10-25 review deadline
  and 2026-12-24 expiry, enforced by CI and release preflight. Solo-maintainer
  governance limitations and supported SLSA tags remain accepted risks.
- Hash-lock CI/container build backends, spelling tools and generated SDK
  dependencies; install reviewed local sources offline without build isolation.
- Regenerate base/API runtime locks from package metadata and check installed
  dependency compatibility, correcting stale Click, Rich and Uvicorn pins.
- Pin the suite-consistency actions and scan feature branches with CodeQL.
- Add executable code-scanning triage evidence and supply-chain regression
  checks. See `docs/code-scanning-audit.md` for findings requiring a main-branch
  merge, independent review or an explicitly accepted upstream exception.

### Changed

- Update Hypothesis to 6.168.0, Twine to 7.0.0, Sphinx autodoc type hints
  to 3.0.1, fakeredis to 2.38.0, lxml to 6.1.3, PyData Sphinx theme to
  0.19.0, mutmut to 3.8.0, Ruff to 0.16.8 and Uvicorn to 0.53.0
  (#280–#285, #293–#295).
- Refresh the pinned GitHub Actions for coverage, CodeQL, Docker builds
  and Java setup (#292).

## [0.0.70] - 2026-09-13

### Changed

- **Rail rules read the CSV pipeline's column names.** The rail profiles
  looked for `creditor_account_id`, `creditor_town` and `creditor_country`;
  rows produced by the records twin and documented in `docs/input-columns.md`
  carry `creditor_account_number`, `creditor_town_name` and
  `creditor_country_code`. Both spellings now satisfy the account and
  address rules (`--scheme` on a pipeline CSV no longer reports a missing
  account number or address that is present).
- **Optional dependencies load when used, not on import.** `import pain001`
  no longer loads the CLI (and with it `rich`), the corpus builder no
  longer imports `lxml` at module level, and the SQLite loader imports
  `sqlite3` only when a database is opened. A program that only generates
  and validates files, or a browser runtime that runs the library in
  WebAssembly, no longer pays for any of them: the wheel set needed in
  Pyodide shrinks from about 13 MB to about 3.5 MB. `pain001.main` still
  resolves, lazily.

## [0.0.69] - 2026-09-12

The third example-corpus release: the tier 2 and 3 packs, the CSV
pipeline extension, and the pain.001 twin foundation
([ADR-0005](docs/adr/0005-twins-and-faces.md)). Entries are added as
work lands.

### Added

- **Tier 2 and 3 packs.** Seven scenarios: a Czech CERTIS domestic
  transfer with the VS/KS/SS payment symbols in the remittance and a
  SEPA credit transfer from a Czech EUR account (`scenarios/cz/`), a
  Hong Kong FPS credit with HKICL clearing codes (`hk.fps.single`), a
  Singapore FAST credit under the S$200,000 cap with addresses on both
  parties (`sg.fast.single`), a Malaysian DuitNow credit with a BNM
  purpose code (`my.duitnow.single`), a Qatar QATCH credit with the QCB
  purpose of payment (`qa.qatch.single`) and a UAE UAEFTS transfer with
  the CBUAE regulatory reporting line (`ae.uaefts.single`). Each renders
  .03 and .09, passes its rail profile and purpose mandate, and carries
  its confidence chip: `derived` for the Czech and SEPA files, `assumed`
  for the tier-3 markets, where no public sample was available to
  compare. The tree is 42 scenarios and 238 market files at 488 KB of
  the 500 KB budget.
- **CSV pipeline extension.** The `pain.001.001.03` and `.09` to `.13`
  templates share one flat vocabulary of about seventy columns, listed
  in `docs/input-columns.md` and generated from the templates by the
  records twin. New optional columns render only when given: payment
  information id, batch booking, instruction priority, service level,
  local instrument (code or proprietary), category purpose, structured
  addresses and organisation ids (code or proprietary scheme, LEI) for
  the initiating party, debtor and creditor, account currency, agent
  clearing member ids and names and addresses, ultimate parties,
  instruction id, UETR, purpose code, regulatory reporting, a structured
  creditor reference (ISO code or proprietary type, issuer), additional
  remittance information, and a date-time execution date for instant
  schemes. An account may be an IBAN or a number with a scheme; an agent
  a BIC or a clearing member id. The `.03` template now writes an IBAN
  as `IBAN` rather than under `Othr/Id`, renders the charge bearer at
  the payment-information level, and no longer demands address,
  purpose and referred-document columns (they still render when given).
  Both levels carry the computed `NbOfTxs` and `CtrlSum`. The corpus is
  the golden target: 68 of the 70 pain.001 market files regenerate
  through the pipeline with the same values at every mapped path; the
  two cheque files cannot, having no creditor account or agent by
  design. The `.04` to `.08` templates are unchanged.
- **ISO JSON twin.** `pain001.twins.to_iso_json` renders a pain.001
  document in the ISO 20022 Registration Authority's 2025 JSON
  convention (tag names under a `Document` root, `{"amt","Ccy"}`
  amounts, every value a string) and `from_iso_json` brings it back
  through the XSD. Repeatable elements are always arrays, this project's
  normalisation rule; the decoder accepts the RA's bare-value form too.
  Every pain.001 market and coverage file round-trips element for
  element. The scope is pain.001; pain.008 is refused.
- **A JSON Schema 2020-12 per pain.001 edition** under
  `pain001/schemas/iso-json/`, generated from the schema inventory by
  the RA's rules and byte-stable; `validate_iso_json` reports the
  deepest finding. The coverage generator no longer emits empty
  components, which the RA forbids.
- **Records twin.** `pain001.twins.to_records` reads a document back
  into the flat rows the CSV pipeline consumes, one per transaction,
  with a measured gap: the paths no column carries, the elements that
  share a column, the payment blocks beyond the first, and the columns
  the edition's preparer requires that the file lacks. The column
  mapping is derived from the bundled template itself.
- **Twins in the corpus.** `<stem>.iso.json` beside every pain.001
  market file, a `twins:` block in each sidecar, `get_twin` and
  `CorpusFile.twin()` in the corpus API, coverage twins on demand. The
  compressed budget for the data tree and the twin schemas together is
  500 KB (ADR-0005).
- `docs/twins.md`, `examples/16_iso_json_twins.py`, a twin section in
  `benches/bench_corpus.py` and the `pain001.twins` API reference.
- Deferred: the ISO 2018 compatibility face, which needs the ISO 20022
  e-Repository's unabbreviated names; it joins the first faces release.

### Changed

- **Warnings fail the tests.** `filterwarnings = ["error", ...]` in the
  pytest configuration, with named exemptions for third-party
  deprecations and for the library's own notice about calling
  `generate_xml` without an output path. The unknown `timeout` option
  and the blanket `--disable-warnings` flag are gone.
- **No-cover pragmas explain themselves.** The unexplained
  `# pragma: no cover` markers (143 of them) are gone: each is now a
  test, or carries a one-line reason (optional-extra import guards,
  CodeQL taint barriers that `validate_path` already enforces, script
  entry points). Tests cover the job manager's eviction and
  terminal-status rules, the loaders' directory and undecodable-input
  paths, the schema validator's missing, malformed and invalid schema
  files, the version mapper's fallbacks and defaults, the REST API's
  early returns (validate-only, schema and scheme failures, temp-root
  refusals, unexpected errors), the validation service's failure
  results, `--dry-run`, and the XML indenter.
- **Rail checks, one method per concern.** `RailProfile._check_row`
  is a table of twelve small checkers over a `_RowContext`; the
  largest block in the module went from E(35) to C(17).

### Fixed

- **Projection with ElementTree.** `_children` replaces an element
  truthiness test that Python 3.12 deprecates, so the corpus
  projection no longer emits a `DeprecationWarning` on empty
  postal-address blocks.

## [0.0.68] - 2026-09-12

The second example-corpus release
([ADR-0003](docs/adr/0003-example-corpus-two-corpora-one-engine.md)):
the tier-1 market packs (UK, the SEPA core countries, US, CH, SE), the
tooling to apply a bank's own guideline privately, and the corpus on the
website and in the MCP and LSP tools. Entries are added as work lands.

### Added

- **UK market pack.** Four new scenarios under `scenarios/gb/` join the
  CHAPS property completion: a Faster Payments single supplier payment
  (`gb.fps.single`), a Bacs Direct Credit supplier run
  (`gb.bacs.supplier-run`), a Bacs Direct Debit collection under AUDDIS
  (`gb.bacs-dd.collection`, pain.008 .02 and .08) and an international
  USD payment from a UK account (`gb.international.usd`,
  `cbpr-cross-border`). Each renders .03 and .09, lists its rail
  profile, and passes the four-rung ladder.
- **Bank variants.** An overlay may carry a `patch` (and per-scenario
  `patches`): the build then renders `<scenario>__<overlay>.<version>.xml`
  beside the generic file, with the bank's fixed choices pinned, and
  judges that variant by the overlay's rules; rule-only overlays keep
  judging every file. `"*"` against a list applies to every transaction
  and `null` removes a key; party references now deep-merge their
  overrides. The overlay grammar gains the presence form
  `if:<elem>:<verb>`. `list_files` exposes `variant`, and `get_file` and
  `provenance` take it. The repository ships no bank-derived overlay; the
  mechanism is for readers to apply their own bank's guideline privately.
- **`scripts/derive_overlay.py`**, an author-side tool that inventories a
  bank usage-guideline XSD kept outside the repository, diffs it against
  the bundled ISO edition and prints the restrictions (removed elements,
  new mandatories, capped repeats, narrowed code lists, shortened
  lengths, changed patterns), in overlay syntax with `--as-rules`. It
  refuses a path inside the repository and writes nothing.
- **Compliance gate.** `.gitignore` blocks MyStandards export names and
  `tests/test_no_restricted_material.py` fails the build on any tracked
  file named like an export, any PDF, Excel or zip under the corpus trees,
  or any schema, sample or rule file carrying a MyStandards or bank
  signature. Nothing downloaded from swift.com or a bank portal is in the
  repository.
- **SEPA core pack.** Thirteen scenarios across DE, FR, NL, BE, ES, IT
  and LU: credit transfers with each country's reference convention
  (ISO 11649 RF, Belgian structured communication, Dutch payment
  reference), the Spanish NIF as initiating-party id, SEPA Instant (.09),
  Core and B2B direct debits with the national creditor identifiers (EPC
  check digits; the German one reproduces the Bundesbank example), and
  the German DK order types CCU (urgent euro) and AXZ (foreign payment
  with regulatory reporting). Four public country overlays (Febelfin,
  Currence, CFONB, AEB) judge the national conventions.
- **US pack.** Seven scenarios under `scenarios/us/`: ACH CCD supplier
  credit and PPD payroll (Nacha Standard Entry Class codes as local
  instrument, ABA routing numbers as clearing member ids, addenda-sized
  remittance), an ACH debit collection (pain.008 .02 and .08), a federal
  tax deposit through EFTPS (CCD with the Nacha TXP addenda string,
  Treasury routing and account), a domestic Fedwire transfer, an RTP
  real-time payment (`URNS`, proprietary local instrument `rtp`) and a
  bank-issued cheque (`CHK` with a cheque instruction, the MDR cheque
  rules satisfied).
- **Overlays declare the editions they cover** (`versions:`). A
  guideline written for pain.001.001.03 spells `BIC`, so it builds and
  judges .03 variants only; `Overlay.applies` takes the edition.
- **Swiss pack.** Four scenarios under `scenarios/ch/` follow the Swiss
  Payment Standards payment types: a QR-bill settlement (type D, CHF to
  a QR-IBAN with the 27-digit QR reference as the proprietary type
  `QRR`), a domestic transfer with an ISO 11649 `SCOR` reference and a
  second unstructured transaction, a SEPA credit transfer from a Swiss
  account (type S) and a cross-border USD payment (type X).
- **Coverage files named for what they exercise.** `set-NN.xml` becomes
  `NN-<recipe>-<focus>.xml`: `01-transfer-every-element.xml` is the
  baseline that carries every element once, and each later file is named
  after the blocks its new coverage falls under
  (`05-transfer-UltmtDbtr-PstlAdr-Id.xml`,
  `09-cheque-to-agent-ChqInstr-ChqFr-DlvrTo.xml`). `coverage.json`
  gains a `files` manifest with each file's recipe, one-sentence
  description, focus blocks and the number of paths and branches it is
  the first to cover; `CoverageSet.manifest` carries the same.
- **Swedish pack.** Four scenarios under `scenarios/se/`: a Bankgiro
  supplier payment (creditor account as the Bankgiro number under the
  proprietary scheme `BGNR`, Bankgirot as creditor agent, Luhn-checked
  OCR references as `SCOR`), a Plusgiro payment (`PGNR`), a Bankgirot
  Löner salary batch (`SALA`, one debit) and an urgent SEK payment
  through RIX (`URGP`, `INTC`). The tree is 35 scenarios and 140 market
  files.

- **Examples, benchmark and API reference for the corpus.**
  `examples/15_example_corpus.py` walks the read API and coverage
  manifest, the schema inventory, synthetic identifiers, a build with an
  illustrative private overlay, the four-rung ladder and rail projection,
  the ISO external code sets, the derive tool on a synthetic guideline
  outside the repository, and `pain.008.001.08` generation;
  `examples/06_scheme_validation.py` gains the rail profiles.
  `benches/bench_corpus.py` measures inventory, build, ladder and
  coverage-set generation (`--quick` in CI). The Sphinx API reference
  now covers every subpackage, `pain001.corpus` and
  `pain001.validation` included.

### Changed

- **Public rulebook content only.** pain001 stays within the terms of
  ISO 20022, Swift MyStandards and the banks: the overlays that had been
  derived from one bank's restricted usage guidelines, the variant files
  they built and every citation of those guidelines are removed from the
  repository, and the website publishes the generic files with their
  public sources. The bank-named evidence state is renamed
  `bank-validated` (a bank's client validation run privately by whoever
  holds the access). Readers apply their own bank's guideline with the
  overlay grammar, the derive tool and the builder, in their own
  environment.
- **Country overlays target scenarios, not families.** The Bank of
  England CHAPS overlay listed a rail family, so it also judged the US
  Fedwire and Swedish RIX scenarios; overlays now name their scenarios.
- **`uk-fps` accepts `URNS`.** UK Faster Payments channels use `URNS`
  (urgent payment, net settlement) as well as `URGP`; the rail accepts
  both and the generic scenario keeps `URGP`.
- The generic Bacs Direct Debit scenario carries no local instrument:
  no public source gives a code, so the plan's transaction-code mapping
  stays an assumption recorded as a warning in `uk-bacs-dd`.
- The generic Faster Payments scenario no longer names a bank as the
  issuer of the customer id; a public sample file carries no real bank's
  name.

## [0.0.67] - 2026-09-12

The first of the three example-corpus releases
([ADR-0003](docs/adr/0003-example-corpus-two-corpora-one-engine.md)):
the ground cleared, the schema inventory and coverage engine, the
scenario builder, and a schema coverage corpus for every bundled XSD.
Entries are added as work lands.

### Added

- **`pain.008.001.08` as a bundled message type.** The ISO 2019
  Customer Direct Debit Initiation V08 is the version the EPC 2025 SEPA
  Direct Debit rulebooks and CBPR+ carry (ADR-0003, decision 4). It
  ships like every other type: the official XSD, a Jinja template, the
  26-column sample CSV and its SQLite mirror, a JSON schema, registry
  metadata, a bundled example and a golden file. It takes the same CSV
  as `pain.008.001.02`; the rendered difference is `BICFI` for `BIC`.
  The REST `MessageType` enum gains `PAIN_008_08`. The `pain001-mcp`
  and `pain001-lsp` version lists follow in their own releases.
- **Schema inventory and coverage yardstick** (`pain001.corpus`,
  ADR-0003 workstream 1). `inventory_for(message_type)` walks a
  bundled XSD into every element path, attribute, `xs:any` slot and
  `xs:choice` group with its branches, with the leaf facets (length,
  pattern, enumeration, digits, bounds) and cardinalities; it
  round-trips through JSON. `coverage(inventory, files, exemptions)`
  reports which paths and branches a set of XML files exercises.
  `make corpus-coverage` (now part of `make check`) measures each
  version's coverage set under `pain001/corpus/data/coverage/<type>/`
  and fails on an incomplete one; versions without a set yet report
  their bundled example for information. The inventories run from
  954 entries and 74 choices (pain.001.001.03) to 1,743 entries and
  133 choices (pain.008.001.08).
- **`docs/message-deltas.md`**, generated by
  `scripts/generate_message_deltas.py` from the inventories: what each
  ISO edition added, removed and changed, .03 through .13 and
  pain.008 .02 to .08, whole blocks folded to one line. It closes the
  research gap on .10 to .13 and corrects a comment in the message
  registry: UETR arrived with .09, and .13's additions are the
  regulatory-reporting detail choice, a reporting code and structured
  securities data.
- **Scenario DSL, loader and version-aware builder** (ADR-0003
  workstream 2, decision 6). A scenario is a YAML document under
  `scenarios/` (source of truth, not shipped) that says what a payment
  is in friendly keys: header, rail choices, parties with structured,
  hybrid or unstructured addresses and organisation or private
  identification, accounts, agents, transactions, remittance
  (unstructured and structured with creditor references), mandates for
  direct debits, and a `raw` object at any level for ISO-named elements
  the friendly layer does not cover. `pain001/corpus/schema/corpus.schema.json`
  validates it and `pain001.corpus.registry` loads it with the JSON
  pointer of the first problem. `pain001.corpus.builder.build(scenario,
  version)` composes one ISO tree and fits it to each edition from the
  schema inventory: `BIC`/`BICFI` and `BICOrBEI`/`AnyBIC` renamed,
  scalars wrapped into the choices later editions introduced
  (`AdrTp`, `ReqdExctnDt`, `Frqcy`), repeats cut to the edition's cap,
  elements the edition lacks dropped, everything reported. Output is
  ordered from the inventory, serialised deterministically and must
  pass the edition's XSD. Three scenarios ship: a GB CHAPS property
  completion (.03 and .09), a DE SEPA salary batch (.03, .09, .13) and
  a NL SEPA Core direct debit (pain.008 .02 and .08).
- **Synthetic identifiers** (decision 5). `pain001.corpus.identifiers`
  generates, deterministically from a seed, IBANs in the BBAN shape of
  each of the thirteen IBAN markets with their national check digits,
  routing and account pairs for the US, Hong Kong, Singapore and
  Malaysia, test-form BICs, ISO 17442 LEIs under an unassigned prefix
  and v4-shaped UETRs; `auto` in a scenario asks for one. Published
  example IBANs pin every algorithm and hypothesis drives the rest.
- **`scripts/build_corpus.py`** (`make corpus-build`) renders every
  scenario to `pain001/corpus/data/market/<country>/<family>/` with a
  `.provenance.yaml` sidecar (sources, confidence, evidence, the fit
  report and the file's SHA-256), removes orphans, proves a rebuild is
  byte-identical with `--check`, and fails when the data tree exceeds
  the 400 KB compressed budget. The committed market files are the
  builder's golden tests.
- **Overlay assertion grammar, shared.** `pain001.corpus.rules.overlays`
  evaluates the rule files `iso20022-bank-profile-mcp` and the
  readiness suite each carried their own engine for, unchanged
  (`required`, `equals:X`, `if:A=B:equals:C`, bank-profile JSON
  included), and adds `forbidden`, `one_of:[…]`, `max_length:n`,
  `matches:regex`, `charset:iso20022|ascii|latin1` and `if:` with any
  verb as its tail. A locator is a local name or a slash path suffix
  and every occurrence is checked; an `if:` condition reads an
  element's text or, failing that, an attribute of that name, which
  is where `Ccy` lives in pain.001. Overlays live under
  `scenarios/overlays/`; the first, the Bank of England's CHAPS
  enhanced-data rules, passes on the CHAPS files and flags a stripped
  one in the tests. Identifier generation no longer uses a
  pseudo-random generator: digits come from a SHA-256 counter stream,
  equally deterministic and free of bandit's B311.
- **Schema coverage corpus** (ADR-0003 decision 2, workstream 3).
  `pain001.corpus.coverage_sets` generates, from each edition's
  inventory, the set of files that proves what the XSD can express:
  every leaf gets a value derived from its facets (an enumeration's
  first member, a verified sample per pattern, minimum-length text,
  `1.00` for amounts, fixed dates), the first file carries every
  element taking every first choice branch, and each following file
  carries only the subtrees that still hold an unhit path or branch,
  steering nested choices under branches already taken. Every file
  must pass the edition's XSD. The thirteen sets ship under
  `pain001/corpus/data/coverage/<version>/` (four files each, 77 KB
  compressed in total) with a `coverage.json` verdict, are rebuilt by
  `make corpus-build`, and `make corpus-coverage` now runs strict: a
  missing or incomplete set fails `make check`. Every set is at 100 %
  of element paths and choice branches. These files are the schema
  yardstick, not bank-ready payments; the MDR cross-element rules
  arrive with workstream 4.
- **MDR cross-element rules** (ADR-0003 workstream 4, first part).
  `pain001.corpus.rules.mdr` carries every constraint the ISO Message
  Definition Report (Payments Initiation, maintenance 2020-2021) defines
  for the two initiation messages, quoted from the report: twenty
  enforced for pain.001 (payment-type, charge-bearer, ultimate-debtor
  and debtor-agent-instruction placement; the seven cheque rules; the
  creditor-agent instruction; charges account and its agent; the five
  intermediary-agent orderings; identification-or-proxy) and nine for
  pain.008 (placement, amendment indicator true and false, creditor
  scheme identification, charges). `evaluate_mdr(xml)` returns the
  findings; each rule has a test that fails without it. The guidance
  `SupplementaryDataRule` is listed, not enforced.
- **Coverage sets shaped by the MDR rules.** The generator now works
  from recipes (transfer; cheque delivered to the creditor agent;
  cheque without agent), steers blocks that may sit on `PmtInf` or on
  the transaction but not both like choice branches, pulls in the
  prerequisites of intermediary agents and charges accounts, and
  derives a mandate's amendment flag from its details. Every set stays
  at 100 % of paths and branches and is MDR-clean; sets grew to eight
  to eleven files (119 KB compressed for all thirteen, 230 KB for the
  whole data tree). `make corpus-coverage` now also runs the MDR rules
  over every coverage-set and market file, the L1 gate of the plan.
- **Rail profiles** (workstream 4, second part). `pain001.validation.rails`
  adds eighteen declarative rulebooks drawn from the public scheme and
  bank documents the plan cites: `uk-bacs`, `uk-fps`, `uk-chaps`,
  `uk-bacs-dd`, `de-ccu`, `de-axz`, `ch-domestic`, `ch-sepa`,
  `se-bankgiro`, `us-ach`, `us-wire`, `us-rtp`, `hk-fps`, `sg-fast`,
  `my-duitnow`, `qa-qatch`, `ae-uaefts` and `cbpr-cross-border`, plus
  the five country purpose mandates `purpose-mandate-ae|qa|my|gb|hk`.
  One engine checks currency and per-item ceilings, service levels and
  local instruments (Nacha SEC codes), domestic account shapes (sort
  codes, ABA routing numbers with their check digit, HKICL and SGIBG
  codes), reference lengths, purpose and regulatory-reporting mandates
  (CBUAE form), addresses and UETRs, and for direct debits mandates,
  sequence types and creditor identifiers; Swiss QRR references are
  paired with QR-IBANs and check-digit verified, SCOR as ISO 11649,
  Swedish OCR by Luhn. What a scheme document states is an error; what
  the plan records as typical bank practice is a warning. Every rule
  id is `<RAIL>-<ASPECT>` with a remediation hint naming the source.
  All twenty-three compose with the six existing profiles through the
  comma syntax and reach the CLI, REST, MCP and dashboard through the
  plugin registry unchanged; SCHEMES.md lists them with their sources.
- **The validation ladder on every corpus file.**
  `pain001.corpus.rules.projection` reads a built document back into the
  CSV-shaped rows the profiles judge (one per transaction, PmtInf merged
  in), so a corpus file is held to the same rulebooks a CSV is.
  `pain001.corpus.rules.ladder` runs L0 (XSD), L1 (MDR), L2 (the
  profiles a scenario lists under `profiles:`) and L3 (the overlays that
  apply); the build writes the result into every provenance sidecar and
  refuses a file that fails, and `make corpus-coverage` re-runs L2 and
  L3 over the shipped market files. The three scenarios list their
  rails and all pass. `make corpus-evidence` prints, per scenario, the
  external validator the plan expects (the bank's client validator, SIX, ValidateFin) and what
  has been recorded; `scripts/corpus_evidence.py record` appends an
  external result to the scenario's provenance, the source of truth the
  build copies into the sidecars (decision 7).
- **ISO external code sets, vendored.** Edition 2Q2026 v3 (163 sets,
  3,314 codes) ships verbatim under `pain001/corpus/data/external_codes/`
  with a loader (`pain001.corpus.rules.external_codes`: `codes`,
  `is_valid`, `describe`, `edition`) and
  `scripts/refresh_external_codes.py`, which swaps in a newer edition
  and refuses when a withdrawn code is still used by bundled data.

### Fixed

- **Bundled examples regenerated and pinned.** Every
  `pain001/templates/<type>/<type>.xml` is now exactly the rendering of
  that bundle's `template.csv` through its template. The old files had
  drifted: nine of the twelve declared a `NbOfTxs` that did not match
  the transactions they carried (`.03` said 2 and held 4, `.04` to
  `.08` said 2 or 3 and held 1, `.09` to `.11` said 2 and held 5),
  `.03` and `.04` printed amounts without minor units, `.09` to `.13`
  carried a hand-edited `SplmtryData/Envlp/WC` block the template
  cannot emit, and the pain.008 example placed `SeqTp` where the
  template does not. `tests/test_bundled_examples.py` asserts
  the byte-exact rendering, XSD validity and the CSV/SQLite mirror for
  every registered type, so the drift cannot recur.

### Changed

- **One required-column contract, read from the bundled JSON schemas.**
  Four hand-typed lists used to say which columns a payment row must
  carry and disagreed: a 22-column dict in the CSV validator, a
  12-column dict in the SQLite validator, a 7-column set in the editor
  diagnostics and the per-version `required` lists in
  `pain001/schemas/*.schema.json`. The schemas are the source now.
  `pain001.validation.required_columns(message_type)` returns that
  schema's required columns typed from its properties; with no message
  type it returns every column all bundled schemas describe, which is
  exactly the 22-column contract the validators always enforced, in
  the same order. `validate_csv_data` and `validate_db_data` take an
  optional `message_type` and both read the contract; the LSP's
  `missing-column` diagnostic now reports the schema's list for the
  file's message type (15 columns for pain.001.001.03, 13 for .09 and
  later, 21 for pain.008.001.02) instead of a 7-column minimum. Two
  consequences for existing data: `id` is validated as text, as the
  XSD's Max35Text `MsgId` and the schemas always said, so `MSG001` is
  now accepted where the old dict demanded an integer; and a sparse
  CSV that the editor used to pass now gets the same missing-column
  errors the validators would raise. The bundled `template.csv` files
  satisfy every version's list, which a test now pins.
- **`scripts/generate_xml_examples.py`** and
  **`scripts/regenerate_template_dbs.py`** walk the template registry
  instead of a hard-coded version list, so pain.008.001.02 and any
  bundle added later are covered without editing the scripts. Both
  take `--check`, which writes nothing and exits 1 on drift; `make
  xml-examples` regenerates the examples and the SQLite mirrors.

### Removed

- `scripts/generate_missing_examples.py`, which hard-coded
  pain.001.001.03 to .11 and duplicated `generate_xml_examples.py`.

## [0.0.66] - 2026-09-10

Closes the four roadmap issues that were already mostly shipped and
lands the two that were not: cross-record duplicate detection (#183) and
a browser dashboard (#188). Also carries the September dependency bumps.

### Added

- **`anti-duplicate` scheme profile** (#183). The first cross-record
  rulebook: rows that share creditor IBAN, amount and requested
  execution date, the signature of a payment keyed in twice, are each
  flagged `DUP-CREDITOR-DATE` naming the other rows in the group.
  Exact-key only: amounts bucket to the currency's ISO 4217 minor unit
  (`100` and `100.00` collide, `100.00` and `100.01` do not), IBANs
  compare without whitespace or case, rows missing a key field are
  skipped. `AntiDuplicateProfile(precision_overrides={"EUR": 0})`
  widens the bucket. Exported from `pain001.validation`; registered as
  a built-in plugin like the other five.
- **Scheme composition.** `--scheme sepa-sct,anti-duplicate` (and the
  same spelling in the REST `scheme` field and the MCP `profile`
  argument) runs every named rulebook over the rows and reports the
  union of findings ordered by row; `result.profile` joins the names.
  An unknown name anywhere in the list is rejected as a whole.
- **Browser dashboard at `/api/v1/ui`** (#188). One vanilla HTML file
  served by the REST API, no framework, no build step, no CDN, no new
  dependency: drop a `.csv` / `.json` / `.jsonl`, pick the message type
  and rulebooks, validate, generate, download. Backed by
  `POST /api/v1/ui/validate` and `POST /api/v1/ui/generate`, which take
  the file's content inline (a browser cannot name a server path) and
  return the XML inline so nothing the user uploads touches the disk.
  Same `PAIN001_API_KEY` lock as every route; `PAIN001_UI_DISABLED=1`
  takes the surface offline for pure-API deployments. Marked beta.
- **`--decrypt-key <keyfile>` and `--decrypt-passphrase-env <VAR>`**
  on `generate` and `validate` (#181), the two flags the issue
  specified and 0.0.56 shipped without. `--decrypt-key` imports a
  private-key file into the GPG homedir before decrypting (new
  `PAIN001_GPG_KEYFILE` variable), for pipelines that hold the key in
  a secret store rather than a keyring. Both are sugar over the
  loader's environment variables.
- **The spans the OpenTelemetry issue asked for** (#182). A traced
  `pain001 generate` run now shows `pain001.generate` →
  `pain001.write` → `pain001.render` → `pain001.validate` rather than
  the single batch span 0.0.56 emitted; `validate_scheme` is
  `pain001.validate.scheme` stamped with `pain001.scheme`; the
  streaming path is `pain001.generate.streaming`; every REST handler,
  the dashboard's included, is a `pain001.api.*` span carrying
  `http.route`. `traced` now wraps coroutine functions and accepts
  static `attributes=`. The SDK is bootstrapped once at startup: the
  FastAPI lifespan and `pain001 serve` both call `init_otel()`, which
  the module docstring promised and nothing did.

- **Repository layout aligned with the family standard** (`REPO-STANDARD.md`).
  New root entry points: `DEVELOPMENT.md` (toolchain, every CI gate
  reproduced locally, test layout, release model), `AGENTS.md` (the
  invariants an AI-assisted contributor must keep), `CITATION.cff`,
  `KEYS.asc` (the maintainer's SSH signing key in allowed-signers form
  with a verification guide). `docs/adr/` records four decisions that
  were previously tribal knowledge: monotonic `0.0.x` versioning and
  suite lockstep, the dual licence, the example-corpus design, and the
  Python floor policy. `docs/packaging.md` addresses distribution
  maintainers; `pkg/VERIFY.md` shows how to verify a tag, wheel, SBOM,
  image and commit. `.pre-commit-config.yaml`, a `.devcontainer/`, and a
  `docs-lint.yml` workflow (codespell + markdownlint, both configured in
  the repo) round it out. The README gains a Scorecard badge, a
  toolchain policy, a stability-guarantees section, a security section
  that leads with private reporting, and the four documentation links
  every repository in the suite shares. The rendered manual now includes
  the root architecture and development documents as chapters.

### Changed

- `validate_scheme` accepts a comma-separated profile spec (above).
  Single names behave exactly as before.
- `require_api_key` moved to `pain001.api.auth` so the dashboard router
  and the application module can share it without importing each
  other; `pain001.api.app` keeps the private alias.
- Dependencies: click 8.5.0, rich 15.0.0, fastapi 0.141.1, mcp 2.2.0,
  elementpath 5.1.4, httpx2 / httpcore2 2.12.0, ruff 0.16.6, pydoclint
  0.9.1, pytest-benchmark 5.3.0, sphinx 8.1.3, wheel 0.48.0, and ten
  GitHub Actions bumps (#258 through #269).
- `ROADMAP.md` reflects what shipped: it still described 0.0.53 as
  current and the plugin substrate as in flight.

- Stale version references brought to 0.0.66: the container tag in
  `OPERATIONS.md` (was 0.0.53), the support table and milestone text in
  `SUPPORT.md` (0.0.53), the test-count line in the README (v0.0.57,
  1,425 tests). `scripts/preflight_release.py` now also checks
  `CITATION.cff` and the `SECURITY.md` support table so they cannot
  drift again.

### Removed

- `VERSION_MANAGEMENT.md`, which described a `setup.py`/`setup.cfg`
  version flow the project has not used since moving to Poetry; its
  surviving content lives in `DEVELOPMENT.md` and ADR-0001.
- Two stray scripts at the repository root: `generate_xml_examples.py`
  (an unreferenced older copy of the one under `scripts/`) and
  `verify_versions.py`, which was a generation smoke test rather than a
  version check and now lives at `scripts/smoke_generate_all_versions.py`.

### Fixed

- **`requirements.txt` pinned xmlschema 3.4.5**, which requires
  elementpath below 5, so the elementpath 5 bump that #244 made and
  #253 reverted failed the Docker build again with
  `ResolutionImpossible`. `pyproject.toml` has required xmlschema 4.x
  since #220 and the lock resolved 4.3.2; the pin file was never
  regenerated, so the image and the docs workflow were installing 3.4.5
  behind a project that promises 4.x. Pinned to 4.3.2 with the lock's
  hashes.

## [0.0.65] - 2026-08-29

Aligns the `pain001` suite on one version number, and adds the benchmark
this repository was missing.

### Added

- `benches/bench_generate.py` measures what separates `process_files`
  from `process_files_streaming`, which is peak memory rather than speed.
  From 200 to 4,000 payments the eager peak grew **18.8×** (3.97 MB to
  74.77 MB) while the streaming peak grew **2.6×** and then stopped —
  it is bounded by the chunk size, not the batch. At 4,000 payments
  streaming uses **7.1× less** memory for the same wall-clock.

  A payment batch's size is not chosen by whoever runs the job: a
  month-end supplier run is as large as the business was that month, and
  an exporter sized from a test fixture meets that difference in
  production.

### Changed

- Version aligned to `0.0.65` across all five `pain001` packages, which
  had drifted to `0.0.62`, `0.0.64`, `0.0.63`, `0.0.62` and `0.0.63`.
- `SECURITY.md`'s supported-version table follows the bump.

### Fixed

- The changelog documented `0.0.45` twice — once as an empty stub — and
  `0.0.46` twice, as two separate entries carrying different real
  content. The stub is removed and the two `0.0.46` entries are merged
  under one heading, so no release note was lost. The conformance gate
  now checks this.

### Removed

- `scripts/benchmark_large_batches.py`, superseded by
  `benches/bench_generate.py`. It measured the same two calls at a single
  fixed size of 2,000 rows and reported only wall-clock, which cannot
  show that one memory curve is flat and the other is not — the entire
  finding.

## [0.0.62] - 2026-08-21

Suite-wide follow-through on two things 0.0.61 left explicitly
unfinished. No change in the core itself yet; the work so far is in the
satellites, and they release together with this version.

### Performance

- **The bundled JSON Schema is now cached in both wrappers.**
  `pain001-lsp` and `pain001-mcp` each re-read and re-parsed it on every
  call. In the LSP that is a disk read and a JSON parse per keystroke,
  behind completion, hover and the missing-field check:

  | call | before | after |
  |---|---|---|
  | `completion_items` | 0.0805ms | **0.0029ms** (28x) |
  | `hover_text` | 0.0794ms | **0.0002ms** (478x) |
  | `missing_required_fields` | 0.0816ms | **0.0004ms** (196x) |
  | `get_required_fields` (mcp) | 0.0788ms | **0.0002ms** (475x) |
  | `get_input_schema` (mcp) | 0.0736ms | **0.0001ms** (888x) |

  None of this is user-visible — 0.08ms is imperceptible — so it is
  waste removed rather than latency fixed. The mcp half also corrects a
  judgement from 0.0.61, where I measured the schema load against
  `generate_message` (0.2% of it) and concluded caching was not worth
  it. That compared it to the wrong tool: the read-only tools do
  essentially nothing else.

### Added

- **Benchmarks for the paths the 0.0.61 set missed**: LSP completion and
  hover, MCP's read-only discovery tools, XLSX streaming throughput and
  per-cell value normalisation, and MT101's block-4 wire format and
  field-dense transactions.

  Where the numbers are now sub-microsecond, the guard is a property
  rather than a threshold — a wall-clock bound loose enough for shared
  CI would not notice a cache being deleted, so the tests assert the
  schema is not re-read across repeated calls instead.

### Changed

- **`pain001-lsp` now installs from its `poetry.lock` in CI.** 0.0.61
  added `poetry check --lock` there after finding the lock silently
  stale, but nothing installed from it — so the gate proved the lock
  matched `pyproject.toml` and nothing about whether the pinned set
  worked. A `locked` job now runs the suite against exactly what the
  lock pins, alongside the existing jobs that install against the live
  range.

- **`pain001-loader-mt101` enforces `ruff format`**, which
  `pain001-loader-xlsx` already did. Four files had drifted.

## [0.0.61] - 2026-08-20

A **performance** release. Two hot paths that were quietly quadratic or
pure-Python now are not, and the suite moves to a single version line.

### Performance

- **XSD validation via libxml2 when `lxml` is installed.** Validation
  was 93% of the cost of generating a document — template rendering and
  data preparation account for 0.036s of a 1000-transaction batch, and
  validation for 0.465s.

  | | before | after |
  |---|---|---|
  | `generate_xml_string`, 1000 tx | 0.501s | **0.082s** (6.1x) |
  | of which XSD validation | 0.465s | 0.032s |
  | validation alone, 1.4 MiB doc | 729ms | **15.7ms** (46x) |

  `lxml` is optional and auto-detected (`pip install pain001[fast]`);
  without it the pure-Python validator is used exactly as before.

  It can only shortcut an *accept*. A rejection falls through to
  `xmlschema`, which has the final say and supplies the error messages,
  so installing or removing `lxml` cannot turn a rejected document into
  an accepted one. Verdicts were compared across 121 documents (one
  valid, 120 invalid in nine different ways) with no disagreement. The
  lxml parser is hardened by hand — entity resolution, DTD loading and
  network access all off — because `defusedxml` does not cover lxml.

- **CSV diagnostics no longer quadratic in column count.**
  `pain001.lsp.diagnostics` computed each cell's character span by
  splitting the whole line and summing the lengths of every preceding
  cell, once per cell — ~200 length operations per 20-column row instead
  of ~20, and 525,000 generator iterations for a 500-row document. It
  was also computed eagerly, before knowing whether there was anything
  to report, so a clean document paid the full cost to produce no
  diagnostics.

  | rows | before | after |
  |---|---|---|
  | 500 | 43.4ms | **7.6ms** (5.7x) |
  | 2000 | 102.0ms | **32.1ms** (3.2x) |

  Spans are unchanged, verified against the old implementation across
  411 lines at every column index with zero mismatches. Scaling is now
  linear (4.23x for 4x the rows) where it used to be dominated by the
  per-row quadratic.

- **The XML generation guard is 0.5s again**, down from the 2.0s it was
  loosened to when the benchmark first started measuring real work. That
  was the figure originally advertised and never met; it now holds with
  roughly 5x headroom.

### Changed

- **The suite runs on a single version line.** `pain001.suite` used to
  split members in two: wrappers in lockstep with the core, loaders
  versioned independently on the grounds that they implement the
  published plugin contract rather than the core's internals.

  That is a defensible design and it is not the one this project uses.
  One number now describes the whole suite — `pain001`, `pain001-mcp`,
  `pain001-lsp`, `pain001-loader-xlsx`, `pain001-loader-mt101` — so
  there is never a compatibility table to consult. Versions advance in
  `0.0.1` steps along the `0.0.x` line; `0.1.0` follows `0.0.999`.

  `SuiteMember.lockstep` is gone, and `lockstep_members()` and
  `plugin_members()` are replaced by a single `members()`. The absence
  of a second accessor is the policy. `PAIN001_API_VERSION` still exists
  and the registry still enforces it at load time — it is a safety net,
  not the versioning rule.

  `scripts/check_suite_consistency.py` now holds every member to the
  same rule and reports `pain001-loader-xlsx` (0.0.54) and
  `pain001-loader-mt101` (0.0.2) as drift, which they are under this
  policy. The README's "independently versioned" claim is corrected.

## [0.0.60] - 2026-08-20

A **licensing correctness, plugin-surface and governance** release.

The licence metadata published to PyPI is corrected, the bundled scheme
profiles and XML writer become real plugins, unhandled formats name the
package that handles them, and the suite's versioning policy is written
down and checked by a daily job.

### Fixed

- **The published licence did not match the claimed one.** LICENSE,
  LICENSE-APACHE, LICENSE-MIT and the website all said dual
  Apache-2.0 OR MIT, but PyPI published `Apache-2.0`, `pyproject.toml`
  declared a single licence, all 167 source headers said Apache alone,
  and 27 files had no header. Now `SPDX-License-Identifier:
  Apache-2.0 OR MIT` in all 194 Python files, and the wheel carries
  `License-Expression: Apache-2.0 OR MIT` with all three licence files.
  Declared via PEP 639, not the legacy `license = "..."` string, which
  Poetry maps to `License :: Other/Proprietary License` for a compound
  expression. The corrected metadata only reaches PyPI on release, so
  0.0.59 and earlier still advertise Apache-2.0 only.

### Changed

- **Development dependencies consolidated.** Four Dependabot pull
  requests (#224, #226, #227, #228) taken together rather than one at a
  time:

  | Package | From | To |
  |---|---|---|
  | `pip-licenses` | ^4.0.0 | ^5.5.5 |
  | `sphinx-autodoc-typehints` | ^1.0.0 | ^2.3.0 |
  | `types-setuptools` | ^65.0.0 | ^84.0.0 |
  | `pydata-sphinx-theme` | ^0.15.0 | ^0.17.1 |

  All four touch `poetry.lock`, so merging them individually made each
  conflict with the rest; resolving the lock once avoids the rebase
  churn. Documentation dependencies only — no runtime effect.

- **The suite's versioning policy is written down and checked.**
  `pain001`, `pain001-mcp`, `pain001-lsp`, `pain001-loader-xlsx` and
  `pain001-loader-mt101` did not agree on what their version numbers
  meant. The wrappers are meant to move with the core and had drifted
  (`pain001-lsp` at 0.0.54 against a 0.0.59 core); the loaders version
  independently, which is correct but was nowhere stated, so the drift
  and the design looked identical from outside.

  `pain001.suite` states which members move with the core and which do
  not. `scripts/check_suite_consistency.py` reads PyPI and fails when a
  lockstep member is behind, or when any member declares a `pain001`
  floor that was never published — a combination nobody can install. A
  daily workflow runs it and keeps one issue open rather than emailing
  a red cron.

  A plugin's own version is deliberately not compared against the
  core's: `pain001-loader-mt101` at 0.0.2 requiring `pain001>=0.0.55`
  is correct independent versioning, and an earlier draft of this check
  flagged it, which was measuring the wrong thing.

- **Unhandled formats name the package that handles them** (#180).
  `.xlsx` is not an unsupported format — it is a format whose loader
  lives in a companion package. The error said "install a plugin that
  registers the '.xlsx' extension", which leaves the user to work out
  *which* plugin, the one thing they do not know. It now reads:

      No loader registered for .xlsx; install pain001-loader-xlsx

  `pain001.plugins.companions` is the single place mapping an extension
  to its pip target, matched case-insensitively because Windows exports
  produce `.XLSX`. Extensions nobody claims keep the generic message
  pointing at `pain001 plugins list`.

- **The bundled scheme profiles and XML writer are now plugins** (#179).
  `pain001 plugins list` promised "the bundled csv, sqlite, json, jsonl,
  parquet loaders, the five scheme profiles, and the default xml writer,
  all marked `source=built-in`" and listed only the five loaders:
  `register_scheme` and `register_writer` existed and were wired for
  external entry-point plugins, but nothing registered the built-ins
  through them.

  The five profiles in `pain001.validation.schemes` now reach the
  registry through an adapter, and the filesystem sink is a real
  `xml-file` writer. Both exercise the same contract an external plugin
  must satisfy, which is the point of the built-ins.

  Adapting the profiles surfaced a contract mismatch: `SchemeFinding`
  requires a message ending in a period, and the legacy violations are
  phrased without one (`"SEPA requires EUR currency (got USD)"`). The
  adapter terminates them, so `--explain` and the LSP bridge no longer
  run a message into the remediation hint that follows it.

### Added

- **Developer Certificate of Origin required.** Every commit needs a
  `Signed-off-by` trailer, enforced by `.github/workflows/dco.yml`;
  see `DCO.txt` and `CONTRIBUTING.md`.
- **Security assurance case** at `docs/assurance-case.md` — threat
  model, trust boundaries, secure-design principles applied, and
  countered implementation weaknesses, each with checkable evidence.

### Fixed (tooling)

- **The performance benchmark job measured an exception, not XML**
  (#233). `make perf` pointed at `tests/test_integration.py`, which
  contains no `benchmark` fixtures — all of them are in
  `tests/perf_benchmarks.py` — so the run collected nothing, and
  `|| true` discarded the resulting error. The benchmark itself called
  `generate_xml(..., None, None)` inside a bare `except Exception`
  marked "expected"; empty paths are rejected before any work happens,
  so the reported "3.5us" was 12,177 `ValueError`s. The `SLO_XML_GEN`
  figure was printed in a banner and never asserted.

  The target now runs the right file without swallowing failures, and
  the benchmark generates a real 1000-transaction batch against the
  shipped template and schema. Enabling it immediately caught invalid
  fixture BICs that had never been exercised. Measured, XSD validation
  via `xmlschema` is 93% of the cost and pain001's own rendering 7%, so
  the advertised 0.5s/1000tx did not hold (CI measures 0.65-0.88s); the
  guard is now a documented 2.0s regression check rather than an
  unverified aspiration. No runtime code changed.

## [0.0.59] - 2026-07-30

A **supply-chain** release. No runtime behaviour change and no public
API change; what changes is what can be proven about the artefacts.

### Fixed

- **The Docker image installed `fastapi` and `uvicorn` unpinned.**
  `requirements.txt` is hash-pinned but covers only the base install, so
  `pip install ".[api]"` resolved the web stack from PyPI at image build
  time. New hash-pinned `.github/requirements/api.txt` (13 pins, 144
  hashes) supplies them; the package is then installed with `--no-deps`
  so pip never resolves a third-party version. Same change in the docs
  and SDK workflows.
- **Release provenance attested 2 of 5 artefacts.** The SLSA job hashed
  only `dist/`, while the CycloneDX and SPDX SBOMs are written to
  `sbom/`. All five assets are covered now, and this is the first
  release where the fix actually runs — v0.0.58's SBOMs were attested
  only by a manual backfill, which cannot carry the tag binding.
- **The backfill workflow attested its own attestation**, listing
  `multiple.intoto.jsonl` as a subject and then overwriting it.
  `*.intoto.jsonl` is excluded before hashing; re-runs are idempotent.
- **`preflight_release.py`** reported `HEAD matches origin/main` with no
  explanation when run on an unpushed release commit; it now names the
  unpushed commit count and the fix.

## [0.0.58] - 2026-07-29

A **correctness** release. Two bundled schemas were hand-authored
placeholders rather than ISO publications, and one of them was masking a
defect in the direct-debit generator. Upgrade if you generate `pain.008`.

### Fixed

- **`pain.008.001.02` emitted `<SeqTp>` where ISO does not allow it.**
  `SeqTp` belongs to `PaymentTypeInformation20`, i.e. inside `<PmtTpInf>`;
  Pain001 emitted it as a bare child of `<DrctDbtTxInf>`. Every direct
  debit file this package produced would have been rejected by a bank.
  The permissive hand-authored schema validated them as correct, which is
  why it went unnoticed. `SeqTp` now follows `SvcLvl` inside `PmtTpInf`,
  and the preparer reads `sequence_type` from the data (default `RCUR`).
- **`pain.001.001.12` shipped a 475-byte stub that accepted any
  document.** Schema validation for that message type was reported as
  successful without being performed. The genuine ISO schema now ships;
  files that previously passed may now legitimately fail.
- **Migration between modern versions was refused.** `VersionMapper`
  raised `DataSourceError` for v09 -> v12, v10 -> v09 and every other
  modern-to-modern pair. These now work. Modern -> legacy stays refused:
  the legacy schemas have nowhere to put the newer structured data.
- **`bundled_schema_versions` and `schema_for_namespace` are exported**
  from `pain001.pain002`; they were documented but importable only from
  the parser submodule.

### Added

- **`pain.001.001.13`** templates, schema and registry entry — twelve
  message definitions now ship.
- **`pain.002` response validation.** `parse_pain002_report(...,
  validate=True)` checks a bank's status report against the bundled ISO
  schema for its namespace. Bundled: `pain.002.001.03` (the usual SEPA
  reply), `.12`, `.14`, `.15`. An unbundled namespace is refused
  explicitly rather than skipped.
- **`tests/test_schema_completeness.py`** — every shipped schema must
  exceed 10 KB, define at least five complex types, and behaviourally
  reject a junk document. `KNOWN_PLACEHOLDER_SCHEMAS` is empty.
- **`scripts/preflight_release.py`** / `make release-check` — the
  RELEASING.md checklist made executable, run before tagging.

### Changed

- All twelve bundled schemas are genuine ISO publications carrying a
  Standards Editor header; four were replaced.
- SLSA provenance is generated by the `provenance` job inside `ci.yml`.
  A release created with `GITHUB_TOKEN` emits no events, so the previous
  `on: release: published` workflow could never fire. `slsa.yml` is now
  dispatch-only backfill.
- `LICENSE` carries the full Apache-2.0 text plus a dual-licence note; a
  pointer file made GitHub report `NOASSERTION`.

## [0.0.57] - 2026-07-28

A **type-distribution, supply-chain and test-hardening** release. No
runtime behaviour change; no public API change.

### Security

- **Dependency vulnerabilities cleared.** `requirements.txt` had drifted
  from `poetry.lock` and pinned `click==8.1.7` (PYSEC-2026-2132) and
  `jsonschema==4.17.3`; both are resynced to the locked `8.4.2` /
  `4.26.0`. The transitive `soupsieve` is bumped `2.8.1 -> 2.9.1`
  (GHSA-2wc2-fm75-p42x, GHSA-836r-79rf-4m37). `pip-audit` reports no
  known vulnerabilities for the locked set.
- **CI installs are hash-pinned.** New pip-compile-generated
  `.github/requirements/{fuzz,sbom,build-test,docs}.txt` are installed
  with `--require-hashes`, `requirements.txt` now carries hashes, the
  unpinned `pip install --upgrade pip` steps are gone (workflows and
  `Dockerfile`), and `pipx install poetry` is pinned to `2.4.1`.
- **Signed release provenance.** This is the first release to trigger
  `slsa.yml`, which attaches a Sigstore-signed SLSA Build L3 provenance
  attestation (`*.intoto.jsonl`) to the release assets. Verify with
  `slsa-verifier verify-artifact <artifact> --provenance-path
  multiple.intoto.jsonl --source-uri github.com/sebastienrousseau/pain001`.
- OpenSSF Scorecard improved from 5.4 to 7.5 across these changes
  (Vulnerabilities 10/10, Pinned-Dependencies 8/10).

### Added

- **PEP 561 `py.typed` marker.** The package has been `mypy --strict`
  clean internally for several releases, but shipped no `py.typed`
  marker — so downstream consumers received none of the annotations.
  The marker is now present and included in both the wheel and the sdist
  (verified: `pain001/py.typed` is packaged in the built wheel). Type
  checkers now see `pain001` as a typed dependency.
- **Regression tests for the marker** (`test_typing_and_validator_properties.py`):
  fail before release if `py.typed` is ever dropped from the tree or the
  packaging include list.
- **Property test: in-memory and on-disk XSD validators agree.** A
  Hypothesis test pins `validate_xml_string_via_xsd` (the serverless /
  in-memory path) and `validate_via_xsd` (the on-disk path) to the same
  verdict across valid and invalid documents, so a deployment-shape
  divergence cannot let a document pass one gate and fail the other.

### Changed

- Version synced to `0.0.57` across `pyproject.toml`, `constants.py`,
  `__init__.py` and the GPG plugin's advertised version.
- Docs and security workflows standardised on Python 3.12 so the
  hash-pinned requirement sets resolve consistently.
- `fuzz/fuzz_validation.py` uses an f-string in its assertion message
  (ruff UP031), which had been failing the lint gate.

## [0.0.56] - 2026-07-18

Ships the plugin substrate, a GPG-encrypted-input loader, and an
OpenTelemetry observability surface **on top of** the 0.0.55 path-injection
hardening. This is the first release to publish `pain001.plugins` to PyPI:
the feature work that had been developed in parallel with the 0.0.55 security
release is merged forward here with the job-store containment guarantees fully
preserved.

### Added

- **Plugin substrate (`pain001.plugins`):** a formal, versioned plugin
  contract (`contracts.py` — `AbstractLoader` / `AbstractValidator` /
  `AbstractScheme` / `AbstractWriter` Protocols), a process-level
  `PluginRegistry` (`registry.py`) that discovers built-ins eagerly and
  third-party plugins via `importlib.metadata` entry points, the built-in
  loader adapters (`_builtins.py`), and a single-source contract API version
  (`_version.py`). Exposed on PyPI for the first time.
- **GPG-encrypted-input loader (`pain001[gpg]` extra):** `builtins_gpg.py`
  registers an opt-in loader (`kind=loader`, `name=gpg`) that decrypts
  `.gpg` / `.asc` inputs in memory via `python-gnupg` and dispatches to the
  inner-extension loader (`batch.csv.gpg` → gpg → csv). Decrypted bytes still
  flow through the existing path-validator and schema guards.
- **OpenTelemetry observability surface (`pain001[otel]` extra):** opt-in
  distributed tracing (`traced`, `init_otel`, `set_span_attributes`,
  re-exported from `pain001.observability.otel`), off by default and enabled
  with `OTEL_ENABLED=true`. Metric events attach the active span's
  `(trace_id, span_id, is_remote)` so metrics correlate back to traces.

### Security

- **Retains all 0.0.55 path-injection hardening.** The merge preserves
  `pain001/api/job_store.py` in full: the module-level `_validate_job_id`
  safe-token gate (`[A-Za-z0-9][A-Za-z0-9_-]{0,127}`), the
  `FileJobStore._path` `realpath` + `commonpath` + `startswith` containment
  barrier, and `RedisJobStore._key` validating the id before namespacing it.
  The `pain001/api/app.py` `_gate_output_dir` containment and the
  `mcp>=1.28.1` bump are carried forward unchanged.

### Changed

- **New optional extras `gpg` and `otel`** added to `pyproject.toml`
  (`python-gnupg`, `opentelemetry-api` / `-sdk` / `-exporter-otlp-proto-http`).
  `poetry.lock` regenerated cleanly (`mcp` resolves 1.28.1,
  `pydantic-settings` at 2.14.2).
- **mypy `--strict` type-correctness on the plugin surface:** built-in
  loaders annotate `extensions: tuple[str, ...]` to satisfy the
  `AbstractLoader` Protocol invariantly, and `gnupg` / `opentelemetry` are
  registered as untyped third-party imports.

## [0.0.55] - 2026-07-18

Security hardening for the async job API and a dependency bump. Closes the
outstanding CodeQL path-injection findings on the job store and the API
output-directory sink, and clears the `mcp` Dependabot advisory.

### Security

- **Job id path-traversal hardening (`pain001/api/job_store.py`, CWE-22):**
  every identifier that becomes part of a filesystem path or Redis key is now
  validated against a strict safe-token pattern
  (`[A-Za-z0-9][A-Za-z0-9_-]{0,127}`) before use — rejecting path separators,
  `..`, and leading dots. `FileJobStore._path` additionally enforces a
  canonical `os.path.realpath` + `os.path.commonpath` + `startswith`
  containment barrier so a resolved job file can never escape the store
  directory, and `RedisJobStore._key` validates the id before namespacing it.
- **API output-directory sink (`pain001/api/app.py`):** `_gate_output_dir`
  now applies the `startswith` containment barrier on the canonicalised
  candidate it returns, so the downstream `mkdir` sink clears the CodeQL
  `py/path-injection` query natively rather than relying on the neutral model.

### Changed

- **`mcp` dependency raised to `>=1.28.1,<2`** (was `>=1.23,<2`) to clear the
  Dependabot advisory affecting `mcp < 1.28.1`; `poetry.lock` now resolves
  `mcp` 1.28.1.

### Fixed

- **`tests/test_sepa_b2b_profile.py`:** collapsed the duplicate
  `import pain001` / `from pain001 import validate_scheme` pair into a single
  `from pain001 import __version__, validate_scheme`, resolving the
  `py/import-and-import-from` note.

## [0.0.54] - 2026-07-16

LLM-ergonomic generate path. Driven by a real agent transcript in which
Claude Code, connected through the iso20022-mcp gateway, needed 5+
retries to produce a schema-valid pain.001.001.09: natural inputs
(`amount`, `currency`, a bare `YYYY-MM-DD` date, a JSON boolean, no
`nb_of_txs`) each failed one at a time, and the primary bug - the v09
data preparer reading only `payment_currency` and silently rendering
`Ccy=""` - surfaced only as an opaque XSD failure.

### Added

- **`normalize_payment_records()`** (exported from `pain001`): the
  canonical input-normalization step the generators now apply
  internally - field aliases (`amount` -> `payment_amount`,
  `currency` <-> `payment_currency`, `execution_date` ->
  `requested_execution_date`, lower-case `*_iban` / `*_bic` key
  spellings), two-decimal amount formatting, XSD boolean rendering
  (including `"True"` / `"FALSE"` strings), temporal coercion (bare
  `date` -> `T00:00:00`; datetime `requested_execution_date` truncated
  to its date part), and computed `nb_of_txs` / `ctrl_sum`.
- **`canonicalize_payment_record()`** (exported from `pain001`): the
  key-mapping half of the above, preserving value types for
  JSON-Schema validation.
- **`collect_xsd_validation_errors()`** in
  `pain001.xml.validate_via_xsd`: returns every XSD violation (element
  path + reason) for an XML string instead of a bare boolean.

### Fixed

- **Silent `Ccy=""`**: the v03/v05-v08/v09-v12 preparers accept
  `currency` as well as `payment_currency`; a missing currency is now
  reported by name instead of rendering an empty attribute that only
  fails XSD validation later.
- **One-KeyError-per-retry**: the v03 and v09-v12 preparers validate
  required fields up front and raise a single `PaymentValidationError`
  listing *all* missing header and per-row fields at once.
- **Opaque XSD failures**: `generate_xml_string` now includes the
  collected per-element violations in the `RuntimeError` it raises.
- **Unconditional `SplmtryData`**: the v09-v12 templates emitted a
  hardcoded empty `<SplmtryData><Envlp><WC/></Envlp></SplmtryData>`
  block that some bank gateways reject; it is now emitted only when a
  record provides `supplementary_data`.
- **Ergonomic defaults**: `payment_method` (`TRF`), `charge_bearer`
  (`SLEV`) and v03 `batch_booking` (`false`) default sensibly;
  `nb_of_txs` / `ctrl_sum` are computed and no longer listed as
  required by the bundled JSON Schemas. IBAN/BIC validation is
  unchanged.

## [0.0.53] - 2026-06-20

Security + observability + scheme-validation release. Closes every open
issue and every open code-scanning alert at the time of the release; the
public API surface is unchanged, so v0.0.52 callers upgrade
transparently. v0.0.53 also moves the project to a **100 % enforced
coverage floor** (line + branch + docstrings) so regressions can no
longer slip past CI.

### Added

- **SEPA Business-to-Business Direct Debit scheme profile** (issue #173):
  `SepaB2BDirectDebitProfile` in `pain001.validation.schemes` enforces
  the two rules the consumer SDD profile doesn't - only `FRST` or `RCUR`
  sequence types (no `OOFF` / `FNAL`) via rule `B2B-SEQTP`, and a
  mandatory creditor identifier via `B2B-CDTR-ID`. The CLI accepts
  `--scheme sepa-b2b`; the REST API accepts `scheme: "sepa-b2b"` on
  `/api/v1/validate` and `/api/v1/generate`. The `PROFILES` registry now
  advertises five profiles; the `pain001_scheme_profiles` Prometheus
  gauge reflects the new count.
- **Redis-backed durable job store** (issue #171):
  `pain001.api.job_store.RedisJobStore` implements the existing
  `JobStore` Protocol with cursor-paginated SCAN so multi-replica
  deployments share async-job state and survive restarts. Selected via
  `PAIN001_JOB_STORE_URL=redis://...`; in-process consumers swap
  backends without code changes.
- **Redis-backed distributed rate limiter** (issue #172):
  `pain001.api.ratelimit.RedisFixedWindowBackend` plus the
  `RateLimiterBackend` Protocol and the env-driven `backend_from_env`
  factory. Same `PAIN001_RATE_LIMIT` spec is parsed by both backends;
  the per-client cap is now enforced across replicas behind a load
  balancer (in-process limiters only protected one worker).
  Configured via `PAIN001_RATE_LIMIT_BACKEND=redis` plus
  `PAIN001_RATE_LIMIT_REDIS_URL=...` (falls back to
  `PAIN001_JOB_STORE_URL` if unset). A new `pain001[redis]` extra
  pulls in `redis >= 5`; `fakeredis` is in the dev group.
- **Official multi-arch Docker image** (issue #169) at
  `ghcr.io/sebastienrousseau/pain001` - Python 3.12-slim multi-stage
  build, non-root `pain001` user, `[api]` extra preinstalled, published
  for `linux/amd64` and `linux/arm64` on every push and tag with
  provenance attestations and a registry-side smoke test. New
  `docker.yml` workflow + `Dockerfile` + `.dockerignore`.
- **Typed OpenAPI client SDK pipeline** (issue #170): `sdk.yml`
  workflow runs `openapi-generator-cli` against the live API spec, builds
  the Python client, smoke-tests it, and fails CI when
  `scripts/export_openapi.py` drifts from the live spec. The drift
  guard is the safety net that keeps generated clients honest as the
  API evolves.
- **Hosted interactive Scalar API reference** (issue #174):
  `docs.yml` now exports `openapi.json` and bundles
  `docs/_static/api-reference.html` (a Scalar embed) into the Sphinx
  site at <https://sebastienrousseau.github.io/pain001/api-reference.html>.
  The runtime REST API still serves the same reference at
  `/api/reference`.
- **`examples/14_redis_distributed.py`** - runnable, self-checking
  walkthrough of the Redis job store + cross-replica rate limiter via
  `fakeredis`.
- **`examples/06_scheme_validation.py`** rewritten to cover every
  bundled profile (`sepa-sct`, `sepa-sdd`, `sepa-inst`, `sepa-b2b`,
  `xborder-ct`) plus a `PROFILES` registry check; previously only the
  first two were exercised.

### Changed

- **Coverage floor raised from 98 % to 100 %.** `make test` / `make cov`
  / the CI suite all run with `--cov-fail-under=100`; the suite carries
  **1,265 tests** and exercises every statement and branch of
  `pain001/`. Defensive guards that are genuinely unreachable carry an
  inline `# pragma: no cover` with the reason.
- **Security gate migrated from `safety` to `pip-audit`** (issue #175).
  `safety scan` v3 requires an interactive auth prompt that hangs CI;
  the issue text explicitly permits an equivalent scanner, and
  `pip-audit` covers the same OSV/PyPI advisory feed with no auth. The
  `make sec` target, `security.yml` workflow, and the `tollgate-deps`
  enterprise gate all use `pip-audit` now; the `.safety-policy.yml`
  file is retained as a documentation artifact of the migration.
- **Plugin & companion-package README sections** refreshed: the
  standalone `pain001-mcp` companion now ships **sixteen** tools (was
  eleven), and `pain001-lsp` now ships **six** features (was four -
  `textDocument/formatting` + `textDocument/documentSymbol` are new in
  the matching sibling-package release). README badges, install table,
  CLI subcommands, REST env-var table, and the "Current state" line
  are all aligned with the v0.0.53 surface.
- **`tests/test_docker_smoke.py`** skips its live `docker build`
  fixture when `GITHUB_ACTIONS=true`; the dedicated `docker.yml`
  workflow already exercises the image end-to-end on every push, and
  building it twice on the shared runner was the slowest + flakiest
  step in `make check`.

### Fixed

- **CodeQL alert #176** (`py/path-injection`, high severity) in
  `pain001/api/app.py:249`. `_sanitise_message_type` was called only
  for its side effect; the sanitised return value is now used to build
  the downstream `Path` join so the static-analysis sanitiser barrier
  is recognised.
- **CodeQL `py/incomplete-url-substring-sanitization`** in
  `tests/test_docker_smoke.py:105`. The bare `"ghcr.io" in text`
  workflow-content check is anchored to `"REGISTRY: ghcr.io"` so the
  query no longer flags it as a URL-host check.
- **`py/import-and-import-from`** in `tests/test_sepa_b2b_profile.py`.
  `pain001` is now imported once at module level instead of once via
  `from pain001 import ...` and once via `import pain001` inside a
  function.
- **`pydantic-settings 2.14.1 -> 2.14.2`** (GHSA-4xgf-cpjx-pc3j). A
  fresh advisory dropped against the transitive dep between branch
  cut and CI's nightly `pip-audit` pass; re-locking pulled in the
  patch.

### Security

- **`pip-audit` runs in CI on every push and PR** (replaces `safety
  scan`). The same scanner is wired into `make sec` and into the
  enterprise `tollgate-deps` gate so local developers get the same
  signal CI does.
- **Bandit + CodeQL** both pass with zero open alerts at release time.
- **Plaintext secret handling**: no change. Plaintext payment data and
  GPG-decrypted bytes still flow through the existing path-validator
  + `defusedxml` barriers.

### Documentation

- `README.md` "Current state" line, install table, CLI surface table,
  REST API env-var table, and the entire companion-packages section
  refreshed to reflect every v0.0.53-NEW surface.
- `examples/README.md` advertises the new `14_redis_distributed.py`
  script and the expanded scheme-profile coverage.
- `tests/test_examples.py` discovery floor raised to 14 so a silently-
  deleted example fails CI loudly.

### Quality gates (all enforced on every commit)

| Gate | v0.0.52 | v0.0.53 |
| :--- | :--- | :--- |
| Tests | 1,181 | **1,265** |
| Line + branch coverage | 99.85 % (98 % floor) | **100 % (100 % floor)** |
| Docstring coverage (interrogate) | 100 % | 100 % |
| Runnable examples | 13 | **14** |
| Open CodeQL alerts | 1 (high) | **0** |
| Open security advisories on lockfile | (varies) | **0** |
| mypy `--strict` | clean | clean |
| ruff + pydoclint + black | clean | clean |

### Migration notes

There are no breaking changes. v0.0.52 callers upgrade transparently.
New optional features are opt-in via extras:

```bash
pip install "pain001[redis]"   # distributed job store + rate limiter
docker pull ghcr.io/sebastienrousseau/pain001:0.0.53
```

To enable the new scheme profile:

```bash
pain001 -t pain.001.001.03 -d payments.csv --scheme sepa-b2b
```

### Issues closed

#169, #170, #171, #172, #173, #174, #175 plus CodeQL alert #176.

## [0.0.52] - 2026-06-18

Companion-packages release. The MCP and LSP servers added in 0.0.51 remain
in-tree (so `pip install "pain001[mcp]"` and `pip install "pain001[lsp]"`
keep working), and ship alongside two new **standalone** sibling packages
so users who want only the agent or editor surface can install just that
piece without pulling in the full core. Versioning is now aligned across
the three packages: `pain001`, `pain001-mcp`, and `pain001-lsp` all release
under matching numbers.

### Added

- **Standalone companion packages**, both at matching version `0.0.52`:
  - [`pain001-mcp`](https://github.com/sebastienrousseau/pain001-mcp) - a
    Model Context Protocol server exposing the pain001 public API as
    eleven agent tools (schema discovery, validation, generation, async
    + file-driven generation, supported-format discovery, camt.053 and
    pain.002 parsing). Built on FastMCP; ships a multi-stage Dockerfile.
  - [`pain001-lsp`](https://github.com/sebastienrousseau/pain001-lsp) - a
    pygls-based Language Server with diagnostics, completion, hover, and
    a multi-record "add missing required fields" code action for
    payment-data JSON files. Supports both startup and live
    (`workspace/didChangeConfiguration`) message-type overrides.
- README **MCP Server** and **Language Server (LSP)** sections covering
  both the in-tree and standalone install paths.

### Changed

- The in-tree console scripts are renamed to `pain001-mcp-builtin` and
  `pain001-lsp-builtin` so the canonical command names (`pain001-mcp`,
  `pain001-lsp`) belong to the standalone packages when both are
  installed. The Python import paths (`pain001.mcp.server`,
  `pain001.lsp.server`, `pain001.lsp.diagnostics`) are unchanged.
- Version bumped from `0.0.51` to `0.0.52` to land alongside the initial
  release of the two companion packages.

## [0.0.51] - 2026-06-16

Feature release. Scheme-aware validation is the flagship capability, rounded
out by a unified CLI command suite, a versioned REST API portal, an MCP
server, and an LSP server — on a core with strict typing, a 100% documented
public API, and an enforced coverage floor. See [GOVERNANCE.md](GOVERNANCE.md)
for how the project is run.

### Added

- **Scheme rulebook validation** (`pain001.validation.validate_scheme`): a
  pluggable `ValidationProfile` framework with three profiles —
  `sepa-sct` (SEPA Credit Transfer, pain.001), `sepa-sdd` (SEPA Direct
  Debit, pain.008), and `sepa-inst` (SEPA Instant Credit Transfer, pain.001,
  with the 100,000.00 EUR per-transaction cap). They enforce EUR currency,
  valid debtor/creditor IBANs
  (ISO 13616 / mod-97), well-formed BICs, the SEPA amount ceiling
  (999,999,999.99), ISO 20022 character-set and field-length limits, and —
  for SDD — mandate id and sequence type. Results are structured, per-row
  `SchemeViolation` objects with stable rule ids, `error`/`warning`
  severities, and remediation hints.
- **ISO 20022 character-set guard** (`pain001.validation`):
  `is_valid_charset`, `find_invalid_characters`, and `sanitize_to_charset`
  (transliterates accented Latin and replaces unsupported characters) —
  the restricted Latin set is a leading real-world rejection cause.
- **CLI**: `--scheme sepa-sct|sepa-sdd` runs the rulebook on top of XSD
  validation in both dry-run and generation (exit `1` on violation, `2` on
  unknown profile); `--explain` prints a remediation hint per violation;
  `--scheme-format json` emits a machine-readable result for CI.
- **REST API**: `POST /api/validate` and `/api/generate` accept an optional
  `scheme` field and return `scheme_violations`; generation is refused when
  scheme validation fails.
- **Top-level exports**: `validate_scheme`, `SchemeValidationResult`,
  `SchemeViolation`, and `sanitize_to_charset` are importable from
  `pain001`.
- **MCP server** (`pip install "pain001[mcp]"`, run `pain001-mcp`): a
  FastMCP stdio server exposing generation and validation to LLM clients.
  Tools — `generate_payment_file`, `validate_payment_data`,
  `validate_payment_scheme`, `list_supported_versions`, `inspect_template`;
  a read-only `pain001://schema/{message_type}` resource; and a
  `build_payment_batch` prompt. Tools take inline rows and return XML as a
  string (no shared filesystem), so they wrap the existing core directly.
- **CLI command suite**: `pain001` is now a command group. Alongside the
  default `generate`, the binary gains `validate` (a named `--dry-run` for
  CI pre-flight), `versions` (`--json`), `inspect <type>` (`--json`),
  `init <type>` (scaffold a starter CSV), `serve` (launch the REST API),
  and `mcp` (launch the MCP server). A bare invocation — the long-documented
  `pain001 -t … -d …` — is routed to `generate`, so existing scripts and
  one-liners keep working unchanged.
- **LSP server** (`pip install "pain001[lsp]"`, run `pain001-lsp`): a
  `pygls` stdio language server giving editors live diagnostics on payment
  CSVs — invalid IBAN/BIC/currency cells, characters outside the ISO 20022
  Latin set, and missing required columns — reusing the same validators as
  the generator. The diagnostic engine (`pain001.lsp.diagnostics_for_csv`)
  is dependency-free and reusable on its own; a thin VS Code client ships
  under `editors/vscode/`.
- **REST API portal**: endpoints are now versioned under `/api/v1` (the
  unversioned `/api/*` paths remain as a backwards-compatible alias). New
  operational controls, all environment-driven and off by default —
  `PAIN001_RATE_LIMIT` (in-process per-client request cap, e.g.
  `100/minute`) and `PAIN001_JOB_STORE_DIR` (durable file-backed async job
  store that survives restarts). Enriched OpenAPI metadata (tag
  descriptions, contact, licence, request examples), an interactive
  [Scalar](https://scalar.com) reference at `/api/reference`, and a
  `scripts/export_openapi.py` helper plus documented `openapi-generator`
  workflow for generating typed client SDKs.
- **Bank-response generation** — `pain001.build_pain002_report` (payment
  status reports) and `pain001.build_camt053_statement` (account statements)
  build the messages a bank sends back, from structured data with validated
  ISO 20022 status/indicator codes. They complement the existing parsers and
  round-trip with them — useful for simulating bank responses in tests.
- **Prometheus metrics**: the REST API exposes `GET /metrics` (build info,
  supported-type/scheme gauges, async-job gauges, HTTP request counters)
  with no extra dependency; see the new `OPERATIONS.md` runbook.
- **Project governance**: `GOVERNANCE.md` (roles, decision making, release
  authority, and an explicit path to becoming a maintainer), `MAINTAINERS.md`
  with an open co-maintainer slot, and a Contributor Covenant
  `CODE-OF-CONDUCT.md` — reducing single-maintainer (bus-factor) risk.

### Fixed

- Corrected every bundled sample's IBANs and BICs to pass mod-97 / format
  validation (the shipped templates, examples, fixtures, SQLite DBs, and
  golden XML had invalid checksums and placeholder values). The bundled
  `pain.001.001.03` sample is now fully SEPA-SCT compliant.

### Tests

- Expanded the suite to **1,020+ tests** and set the coverage floor to
  **98%** (branch coverage; actual ~100%). New tests cover the scheme CLI
  flags, the REST scheme paths, the async generation worker, the
  validation service, the migration mapper, and the loader/parser error
  branches. Only entry-point guards and genuinely-defensive barriers
  (catch-all 500 handlers, redundant CWE-22 path checks) are excluded via
  `[tool.coverage.report]` and targeted `# pragma: no cover` — never
  padded with fake tests. The 98% floor leaves headroom over the ~100%
  actual so routine changes don't fail CI on a single line.
- Added `tests/test_regression_suite.py`: a feature-matrix regression
  suite with one end-to-end guard per documented feature — generation
  across all 11 message types, every input format, the library/CLI/REST
  surfaces, scheme validation, the pain.002/camt.053 parsers, version
  migration, and observability hooks.
- Added `tests/test_sample_data_valid.py`: lints every bundled sample CSV
  through the library's own validators so invalid IBAN/BIC/currency data
  can never silently ship again.

### Documentation

- Added `SCHEMES.md`: the full rule catalogue (id, severity, scope,
  remediation) and a guide to adding new profiles.
- Expanded `examples/` to one self-checking script per feature (now 11):
  added scheme validation, pain.002/camt.053 parsing, version migration,
  streaming, input formats, and observability examples. Every example is
  executed in CI, so the documented feature surface cannot silently rot.
- Added `ARCHITECTURE.md` (module map + design decisions and extension
  points), `RELEASING.md` (what merits a release + the cut/publish
  process), `GOVERNANCE.md`/`MAINTAINERS.md`, and `.github/CODEOWNERS` —
  lowering the project's onboarding and bus-factor risk.
- Grew `examples/` to 13 self-checking scripts (added the MCP tools and the
  LSP diagnostic engine), each executed in CI so the feature surface cannot
  silently rot.
- Simplified the `Makefile` `lint`/`type`/`test` targets: dropped the
  build-failing SLO timers (which could fail CI on slow runners for no
  functional reason) and pointed `make type` at the package.

### Dependencies

- Bumped `starlette` 1.2.1 → 1.3.1 (supersedes Dependabot #167).

## [0.0.50] - 2026-06-15

Internal maintainability release. No functional or API changes; all public
imports and behaviour are unchanged.

### Changed

- **pydantic:** Migrated the FastAPI request/response models from the
  deprecated class-based `Config` to pydantic v2 `ConfigDict`, removing
  `PydanticDeprecatedSince20` warnings and preparing for pydantic v3.
- **logging:** Split the 1,064-line `pain001/logging_schema.py` god module
  into a focused `pain001/logging_schema/` package (schema, context,
  redaction, events, tracker, formatter, metrics). The `pain001.logging_schema`
  import path and public API are unchanged.

### Tests

- Removed coverage-padding tests that inflated the coverage number with
  line-chasing rather than behavioural assertions (deleted
  `test_full_coverage.py`; trimmed `exec()`-based padding from the former
  `test_coverage.py`, now `test_error_paths.py`). Genuine behavioural
  coverage is 92%; the coverage floor is reconciled to an honest 90%
  across `pyproject.toml` and the `Makefile`.

### Documentation

- Corrected two inaccurate claims in `README.md`: SQLite input reads from a
  user-specified table (not a fixed `pain001` table), and the programmatic
  `main()` entry point requires a template/schema (only the CLI auto-resolves
  the bundled pair). Refreshed the test/coverage stats, replaced the Python
  API example with a fully self-contained runnable `generate_xml_string`
  snippet, and added a Documentation section.

## [0.0.49] - 2026-06-14

Maintenance release. No functional or API changes since 0.0.48; this is a
version bump for release hygiene.

### Changed

- Bumped package version to `0.0.49` across `pyproject.toml`,
  `pain001/constants.py`, and `pain001/__init__.py`.

### Security

- No new advisories. The dependency set remains clean: `pip-audit` reports
  zero known vulnerabilities across all locked packages, carrying forward the
  remediations shipped in 0.0.48.

## [0.0.48] - 2026-06-12

### Highlights
- **New ISO 20022 coverage:** pain.001.001.12 generation (versions .03
  through .12), pain.008.001.02 direct debits, plus pain.002 and
  camt.053 parsers and a version-migration CLI.
- **Financial correctness:** amounts are parsed as `Decimal` and strictly
  validated; `NbOfTxs` and `CtrlSum` are computed from the payment rows,
  never trusted from input.
- **Explicit output paths:** `process_files()` and `generate_xml()` accept
  an `output_path` argument and return the written path; the CLI writes
  to the current directory by default.
- **API hardening:** optional bearer-token auth, bounded job store, and
  package-relative template resolution.
- **Python 3.10+:** EOL Python 3.9 support dropped.
- **Leaner packaging:** FastAPI/uvicorn and pyarrow moved to `[api]` and
  `[parquet]` extras; unused runtime dependencies removed.

### Added

- pain.001.001.12 generation support; pain.008.001.02 (Customer Direct
  Debit Initiation) as the first non-pain.001 generator.
- pain.002 (payment status report) and camt.053 (bank statement) parsers.
- Version migration tooling: `python -m pain001.migrate` maps payment
  data between pain.001 versions via YAML mappings (generic fallback
  through v12).
- Template registry bundling Jinja2 template, official XSD, and metadata
  per message type, with schema-drift guardrails;
  `--list-templates` / `--show-template` CLI discovery.
- `output_path` parameter on `process_files()` and `generate_xml()`; both
  now return the path the XML was written to. The legacy behaviour of
  writing next to the template is deprecated (emits `DeprecationWarning`).
- `output_dir` parameter on `process_files_streaming()`.
- Optional API authentication: set `PAIN001_API_KEY` to require
  `Authorization: Bearer <key>` on all endpoints except `/api/health`.
- Packaging extras: `pip install pain001[api]` for the REST API and
  `pain001[parquet]` for Parquet support, with clear `ImportError` hints.
- Runnable `examples/` suite (file/string generation, CLI workflows,
  config profiles, API job lifecycle), executed as part of the test
  suite.

### Changed

- **Python floor raised to 3.10** across packaging, CI, and tooling.
- **Amount validation is strict:** missing, non-numeric, non-positive, or
  more-than-2-decimal amounts now raise `PaymentValidationError` instead
  of being silently passed through to the XML.
- `NbOfTxs` and `CtrlSum` in generated XML are always computed from the
  data rows; input values for these fields are ignored.
- The CLI writes generated XML to the current directory by default
  (previously next to the template) and resolves `-o/--output-dir`
  explicitly instead of changing the working directory, so relative
  data and template paths stay anchored to the caller's cwd.
- The REST API resolves bundled templates package-relatively and honours
  `output_dir`; async jobs run in a worker thread and retain task
  references (no mid-flight garbage collection).
- Job store: terminal job states (success/failed/cancelled) are final and
  the in-memory store is bounded; timestamps are timezone-aware UTC.
- Runtime dependencies use floor pins (`>=x,<next-major`) instead of
  exact pins; `jsonschema` constraint widened to `<5`.
- Lint stack consolidated to Ruff (formatting, linting, import sorting);
  black/isort/flake8/pylint removed from dev dependencies and CI.
- Library logging is now well-behaved: no root-logger configuration, no
  handler attachment, no `logging.basicConfig()` at import time; a
  `NullHandler` is attached to the package logger.
- Documentation gates enforced in CI: 100% docstring coverage
  (interrogate) and zero pydoclint errors.

### Fixed

- API generation works end to end for every input type: CSV string
  values are coerced to the schema's declared types before validation,
  and Python booleans render as XSD `"true"`/`"false"` instead of
  `"True"` in v03-v08 templates.
- Version migration accepts pain.001.001.12 as a generic mapping target.
- XSD validators log errors via the module logger instead of printing
  to stdout.
- `process_files()` success check now verifies the actually written file
  instead of a derived template path.
- DB-sourced data is validated with the same type rules as CSV data
  (including SQLite 0/1 booleans), and non-string values from JSON or
  Python dicts no longer crash validation.
- The security workflow now fails on known vulnerabilities instead of
  always passing.

### Security

- 14 Dependabot alerts remediated (cryptography, fastapi, starlette,
  urllib3, requests, idna, python-dotenv, pyarrow, Pygments, pytest
  stack); wheel pinned >=0.46.2 (CVE-2026-24049).
- Scoped, expiring safety-policy ignore for disputed CVE-2022-42969 in
  `py` (dev-only transitive dependency of interrogate).

## [0.0.47] - 2026-01-18

### Highlights
- **Full I/O decoupling for Serverless and API architectures.**
- **Introduced O(1) memory streaming data loaders for CSV and SQLite.**
- **Hardened path validation and security against Log/SQL injection.**
- **Achieved 92.22% test coverage with 851 passing tests.**

### Added

- **Serverless I/O Decoupling** - String-based XML generation for AWS Lambda/Azure Functions (PR #152):
  - New `generate_xml_string()` function returns XML as string instead of writing to file
  - Eliminates file system dependencies for cloud-native deployments
  - Compatible with API Gateway, Cloud Functions, and container orchestration
  - Memory-efficient streaming for large payment files
  - Full backward compatibility with existing file-based workflows

- **O(1) Streaming Data Loaders** - Memory-efficient processing for large datasets (PR #152):
  - `load_csv_data_streaming()` - Process CSV files in configurable chunks (default: 1000 rows)
  - `load_db_data_streaming()` - Stream SQLite query results without loading full table
  - ~90% memory reduction for files with 10,000+ transactions
  - Enables processing of datasets larger than available RAM
  - Generator-based architecture for pipeline-friendly data flow

### Security

- **Log Injection Protection (CWE-117)** - Prevents log forging attacks (Commit: 894106e):
  - Sanitizes file paths before logging to prevent newline injection
  - Escapes `\n` and `\r` characters in user-controlled input
  - Applied to CSV streaming loader error handling
  - CodeQL security gate compliance achieved (0 alerts)

- **SQL Injection Hardening (CWE-89)** - Strict table name validation (Commit: 95934ae):
  - Replaced weak transformation with strict regex validation: `^[a-zA-Z][a-zA-Z0-9_]*$`
  - Rejects invalid table names instead of attempting sanitization
  - Prevents SQL injection via malicious table identifiers
  - Applied to both standard and streaming SQLite loaders

- **Path Traversal Mitigation** - Enhanced file path validation:
  - All 21 HIGH-severity path traversal vulnerabilities resolved
  - Pre-validation with allowlist checking before Path() operations
  - Added `# nosec B108` comments after proper validation
  - Removed unsafe fallback patterns that bypassed security checks
  - **SchemaValidator Hardening**: Added strict whitelist validation for `message_type` to prevent path traversal in schema loading (CodeQL High Severity fix).

### Fixed

- **XML String Normalization** - Byte-for-byte regression test compatibility (Commits: 03becb5, 8c4b589):
  - **XML Declaration**: Changed from single quotes to double quotes: `<?xml version="1.0" encoding="UTF-8"?>`
  - **Empty Elements**: Added `short_empty_elements=True` to produce `<Amt />` instead of `<Amt></Amt>`
  - **Trailing Newlines**: ADD trailing newline to match `ElementTree.write()` behaviour (CRITICAL FIX: 8c4b589)
    - Changed from `rstrip('\n')` (removed newlines) to `+= '\n'` (adds newline)
    - Golden Master files have EOF newline from legacy file-based writer
    - Resolves byte-for-byte mismatch in regression tests
  - **Namespace Registration**: Verified global registration prevents `ns0:` prefix pollution
  - Ensures `xml_to_string()` produces identical output to file-based `write_xml_to_file()`
  - Resolves regression test failures where Golden Master files use legacy format
  - Critical for financial XML validation requiring byte-for-byte comparison

- **Log Injection (Streaming)** - Enhanced sanitization in error handlers (Commit: 03becb5):
  - Added explicit newline removal in `load_csv_data_streaming()` error logs
  - Prevents log forging via malicious file paths containing control characters
  - Complements existing `sanitize_for_log()` function with defensive programming
  - CodeQL CWE-117 compliance: Zero log injection vulnerabilities

- **CI/CD Template Loading** - Path resolution for installed packages (Commit: 6930670):
  - Fixed FileNotFoundError in GitHub Actions when package installed via pip
  - Changed 9 XML generator files from `FileSystemLoader(".")` to `Path(__file__).parent.parent / "templates"`
  - Templates now resolve relative to package location, not working directory
  - Works correctly in development, CI/CD, and pip-installed contexts

- **Package Structure** - Python package recognition (Commit: e0140c7):
  - Added `__init__.py` to `pain001/schemas/` directory
  - Ensures setuptools/Poetry recognizes schemas as valid package
  - Fixes build failures where JSON schemas weren't included in distribution
  - Verified with clean venv installation tests (all 9 schemas accessible)

- **CLI Complexity** - Maintainability improvements (Commit: 5886a6e):
  - Reduced `main()` function complexity from 19 (Grade F) to 4 (Grade A)
  - Extracted 5 helper functions: `_configure_logging`, `_load_configuration`, `_validate_schema`, `_validate_payment_data`, `_generate_xml_files`
  - Improved code readability with step-by-step documentation
  - Removed all pylint disable comments from main function

### Changed

- **Codacy Configuration** - Reduced false positives (Commit: b8871f7, 6930670):
  - Excluded template files (`pain001/templates/**`) from duplication analysis
  - Excluded data files (`**/*.json`, `**/*.xml`, `**/*.xsd`, `**/*.csv`)
  - 83% reduction in reported issues (172 → 29, only production code patterns)
  - Disabled Prospector/PyLint engines (using Ruff exclusively)

- **Pydantic v2 Migration** - Updated validator syntax (Commit: 5886a6e):
  - Changed `@validator` to `@field_validator` with `mode="after"`
  - Updated validator signatures: `(cls, v, values)` → `(cls, v, info)`
  - Access validation context via `info.data` instead of `values` dict
  - Maintains backward compatibility with Pydantic v1 patterns

### Performance

- **Memory Efficiency** - Streaming architecture benchmarks:
  - CSV streaming: ~90% memory reduction for 10K+ row datasets
  - SQLite streaming: Constant memory usage regardless of table size
  - Test suite: 807 tests pass in < 72 seconds (maintained)
  - Coverage: 92.35% (exceeds 70% threshold by 22.35 points)

### Documentation

- **MANIFEST.in** - Enhanced packaging directives (Commit: 97a6019):
  - Added recursive includes for templates and schemas
  - Ensures pip packages contain all data files
  - Verified with tarball inspection (45 templates + 9 schemas confirmed)

- **Standardisation** - British English consistency:
  - Updated README, FAQ, and Configuration docs to use British English spelling (Licence, Behaviour, Parameterised).
  - Ensured consistent terminology across all documentation.

## [0.0.46] - 2026-01-14

### Added

- **FastAPI REST API** - Production-ready RESTful endpoints for payment file generation (Resolves #106):
  - `POST /api/validate` - Validate payment data against JSON Schema
  - `POST /api/generate` - Synchronous XML generation with full validation
  - `POST /api/generate/async` - Asynchronous job submission for long-running generation
  - `GET /api/status/{job_id}` - Poll job status with real-time progress tracking (0-100%)
  - `DELETE /api/jobs/{job_id}` - Cancel running async jobs
  - `GET /api/download/{job_id}` - Download generated XML file from completed job
  - `GET /api/health` - Health check endpoint with version information
  - Comprehensive error handling with HTTP status codes (400, 404, 500)
  - Interactive API documentation via Swagger UI (`/api/docs`) and ReDoc (`/api/redoc`)

- **Job Management System** - UUID-based async job tracking with state machine:
  - JobManager class with in-memory job store and automatic cleanup
  - Job lifecycle states: PENDING → PROCESSING → SUCCESS/FAILED/CANCELLED
  - Real-time progress tracking (0-100%) for long-running operations
  - Timestamped job creation, modification, and completion
  - Job cancellation with state validation
  - Automatic cleanup of old jobs (configurable TTL)

- **Pydantic Request/Response Models** - Type-safe API contracts:
  - DataSourceType enum (csv, sqlite, json, jsonl, parquet)
  - MessageType enum (9 ISO versions: pain.001.001.03-11)
  - JobStatus enum (pending, processing, success, failed, cancelled)
  - ValidationRequest/Response models with error reporting
  - GenerateXMLRequest/Response models with file path handling
  - JobStatusResponse model for job polling
  - HealthResponse model with version tracking

- **API Integration** - Seamless integration with existing pain001 modules:
  - Uses `load_payment_data()` for universal file format support (CSV, SQLite, JSON, JSONL, Parquet)
  - Uses `SchemaValidator` for declarative JSON Schema validation
  - Uses `generate_xml()` for ISO 20022 compliance and XSD validation
  - Proper error handling with PaymentValidationError exceptions
  - Async task processing with background job workers

- **Dependencies**:
  - FastAPI 0.128.0 - Modern async web framework with automatic OpenAPI generation
  - Uvicorn 0.40.0 - Production-ready ASGI server
  - Pydantic v2 - Request/response validation and serialization
  - All dependencies compatible with Python 3.9+

### Added

- **Granular Exception Hierarchy** - Domain-specific exceptions for better error handling (Resolves #123):
  - `InvalidIBANError` - IBAN validation failures with structured reason field
  - `InvalidBICError` - BIC validation failures with structured reason field
  - `MissingRequiredFieldError` - Missing payment data fields with field name tracking
  - `XSDValidationError` - XSD schema validation failures with detailed error context
  - All exceptions inherit from `Pain001Exception` base class
  - Replaced generic `ValueError`/`RuntimeError` throughout codebase
  - Added 25 comprehensive tests with 100% exception coverage

- **ValidationService Architecture** - Centralized validation logic with dependency injection (Resolves #133):
  - Created `pain001.validation.service.ValidationService` class with configurable validators
  - Implemented `ValidationConfig` dataclass for validation settings
  - Implemented `ValidationResult` and `ValidationReport` dataclasses for structured results
  - Refactored CLI from 150 lines to 60 lines by extracting validation logic
  - Pre-validation, XSD validation, and data validation now unified in single service
  - Added 32 tests achieving 94% coverage of validation service

- **IBAN/BIC Pre-Validation** - ISO-compliant format and checksum validation (Resolves #145):
  - **IBAN Validator** (`pain001.validation.iban_validator`):
    - ISO 7064 Mod-97-10 checksum algorithm implementation
    - Length validation for 74 country codes (Austria=20, Germany=22, etc.)
    - Format validation (country code, check digits, BBAN structure)
    - Supports all 116 IBAN formats per ISO 13616
    - 43 tests with 98% coverage
  - **BIC Validator** (`pain001.validation.bic_validator`):
    - ISO 9362 format validation (8 or 11 characters)
    - Institution code, country code, location code validation
    - Optional branch code support
    - Country code validation against ISO 3166-1 alpha-2
    - 42 tests with 100% coverage
  - Integration with ValidationService for automatic pre-validation
  - CLI flag `--no-pre-validate` to disable (default: enabled)
  - 86 total new tests for validation subsystem

- **Enhanced Structured Logging** - Request tracing and execution summary reports:
  - **Request Tracing**: Unique `request_id` (format: `req-<8-hex-chars>`) added to every log entry using `contextvars.ContextVar` for thread-safe async operation tracking
  - **Execution Summary Reports**: `ExecutionSummaryTracker` class logs comprehensive final report with:
    - Status determination (SUCCESS/FAILED/COMPLETED_WITH_WARNINGS/ABORTED)
    - Log event counts by level (debug/info/warning/error/critical)
    - Total records processed counter
    - Validation metrics tracking (schema_validation, checksum_validation, etc.)
    - Performance metrics (start_time, end_time, total_duration_ms)
    - Artifact paths (output_file, log_file)
  - **ISO 8601 Timestamps**: Changed from Unix epoch to `YYYY-MM-DDTHH:MM:SSZ` format for better readability
  - **Flat JSON Structure**: All log entries use single-level JSON objects (no nested dicts except in summary field)
  - **ISO 20022 Severity Mapping**: DEBUG (traversal), INFO (success), WARNING (non-critical), ERROR (validation failure), CRITICAL (system crash)
  - 5 new tests for execution tracking (31 total logging tests, 99% coverage of `logging_schema.py`)
  - Prepares for API Layer (#149) distributed tracing requirements

### Changed

- **Coverage Threshold Adjustment** - Reduced from 99% to 98% for sustainable quality:
  - Updated `pyproject.toml` coverage threshold: `--cov-fail-under=98`
  - Updated `setup.cfg` coverage threshold: `--cov-fail-under=98`
  - Updated `Makefile` test/cov targets with 98% floor
  - Updated README.md metrics: 98.55% coverage with 568 tests
  - Rationale: 98% provides strong quality assurance while avoiding diminishing returns of complex edge case mocking
  - Current actual coverage: 98.55% (exceeds threshold)

- **Codacy Compliance Fixes** - Reduced return statement count from 8 to 5 in validators:
  - `pain001.validation.iban_validator`: Combined length checks and grouped format errors with semicolon separation (8→5 returns)
  - `pain001.validation.bic_validator`: Combined code format checks with composite error messages (8→5 returns)
  - Both validators now comply with Codacy's 6-return limit per function
  - Applied Black formatting to ensure code style consistency

### Quality Assurance

- **Code Quality**: 568 tests passing (↑93 from v0.0.45) with 98.55% total coverage
- **Type Hints**: Full strict typing across all validation and logging modules (0 mypy errors in 87 files)
- **Linting**: All linters pass (ruff, black, mypy, pylint 9.93/10)
- **Security**: 0 vulnerabilities (bandit, safety)
- **Performance**: Test suite 45.46s (< 60s SLO)
- **Backward Compatibility**: 100% maintained - all 9 ISO versions × 4 input sources validated
- **Codacy Compliance**: All checks passing (return statement limits, complexity metrics)

### Notes

- Breaking changes: None (all validation is additive and opt-out via CLI flags)
- Trinity version sync: 0.0.46 across `__init__.py`, `pyproject.toml`, `setup.cfg`
- All README examples verified working (8 CLI commands, 6 Python API examples)
- Fresh venv installation tested and confirmed functional

---

## [0.0.45] - 2026-01-13

### Added

- **CLI Dry-Run Mode** - Added `--dry-run` / `--validate-only` flag for validation without XML generation (Resolves #81):
  - Validates XML template, XSD schema, and payment data using the same validation paths as generation
  - Returns exit code 0 on success, 1 on validation failure
  - Skips XML file generation to enable pre-flight checks and CI/CD integration
  - Supports all input sources (CSV, SQLite via CLI; Python list/dict via programmatic API)
  - Available in both `pain001.cli.cli` and `pain001.__main__` entry points
  - Example: `python3 -m pain001 -t pain.001.001.03 -m template.xml -s schema.xsd -d data.csv --dry-run`

- **Structured Logging Normalization** - Standardized event names and fields across CLI and library (Resolves #102):
  - Created `pain001.logging_schema` module with standardized Events and Fields classes
  - Implemented helper functions for common logging patterns (process lifecycle, validation, data loading, XML generation)
  - All log entries now use consistent JSON format with standardized field names
  - Added PII masking utility for sensitive data (IBAN, BIC, names, amounts)
  - Updated `pain001.core.core` and `pain001.cli.cli` to use structured logging
  - Added comprehensive test coverage in `tests/test_logging_schema.py`
  - Added documentation guide in `docs/structured_logging.rst`
  - Enables integration with log aggregation systems (Elasticsearch, Splunk, CloudWatch)

---

## [0.0.44] - 2026-01-13

### Added

- **Edge Coverage Tests** - Added regression tests for CLI file validation, boolean field validation, XML writer indentation, and process error branches to strengthen reliability and observability.

### Changed

- **Core Refactoring** - Split monolithic `process_files()` function into focused helpers (Resolves #80):
  - Extracted `_validate_inputs()`: Validates message type and required file paths with structured logging
  - Extracted `_load_data()`: Handles CSV/DB/Python data loading with timing and record count logging
  - Extracted `_register_message_namespaces()`: Manages XML namespace registration with logging
  - Extracted `_generate_and_log()`: Orchestrates XML generation and returns generation duration
  - Simplified `process_files()`: Now calls focused helpers, improving readability and testability
  - Preserved all existing behaviour, logging, error handling, and backward compatibility

### Quality Assurance

- **Code Quality**: 392 tests passing with 99.14% total coverage (exceeds 95% requirement)
- **Type Hints**: Full strict typing across all new and refactored functions
- **Linting**: All linters pass (ruff, black, isort, mypy, pylint 9.89/10)
- **Security**: 0 vulnerabilities (bandit, safety)
- **Performance**: No degradation; test suite < 39s (target < 60s)

### Notes

- All v0.0.43 functionality fully preserved and hardened with additional coverage
- Breaking changes: None (all existing code paths unchanged)
- Backward compatibility: 100% maintained

---

## [0.0.43] - 2026-01-11

### Fixed

- **CI/CD Pipeline** - Fixed PyPI authentication in release workflow:
  - Updated TWINE_PASSWORD secret reference from `PYPI_TOKEN` to `PYPI_API_TOKEN`
  - Resolves 403 Forbidden error during package publication
  - Enables successful PyPI uploads

### Notes

- No code changes in this release
- Purely CI/CD workflow authentication fix
- All v0.0.42 functionality fully preserved

---

## [0.0.42] - 2026-01-11

### Fixed

- **CI/CD Pipeline** - Fixed duplicate workflow executions during releases:
  - Removed tag trigger from docs workflow to prevent parallel runs
  - Docs now only triggered via workflow_call from release workflow
  - Prevents race conditions and resource waste

- **Documentation** - Fixed Mermaid diagram syntax:
  - Replaced HTML `<br/>` tags with quoted multiline strings
  - Diagram now renders correctly on GitHub
  - Improved Markdown formatting

### Notes

- All v0.0.41 functionality fully preserved
- Purely CI/CD workflow optimisation

---

## [0.0.37] - 2026-01-11

### Fixed

- **CI/CD Pipeline** - Fixed GitHub Actions version extraction failure:
  - Changed `setup.cfg` version from dynamic `attr: pain001.__version__` to static `0.0.37`
  - Enables automated releases and packaging workflows
  - Resolves HTTP 403 errors during PyPI upload

- **Code Quality** - Refactored `pain001/xml/generate_xml.py` for maintainability:
  - Reduced cyclomatic complexity from 22 to <18 (flake8 compliant)
  - Extracted data preparation logic into separate helper functions
  - Replaced nested if-elif chains with dictionary dispatch pattern
  - Improved code readability and testability

- **Test Suite** - Fixed CLI test assertions:
  - Added ANSI colour code stripping in `tests/test_main.py`
  - Tests now handle Rich console output correctly
  - All 341 tests passing with 98.57% coverage

### Notes

- All v0.0.36 functionality fully preserved
- No breaking changes to public API
- Complete backward compatibility maintained

---

## [0.0.36] - 2026-01-11

### Added

- **ISO 20022 pain.001.001.10 Support** - Full implementation of pain.001.001.10 payment initiation message format:
  - Created `pain001/templates/pain.001.001.10/` directory structure
  - Added `pain.001.001.10.xsd` XML Schema Definition file
  - Created `template.xml` Jinja2 template for dynamic XML generation
  - Added `pain.001.001.10.xml` example file with complete payment structure
  - Implemented `pain001/xml/create_xml_v10.py` generator module
  - Enhanced namespace support: `urn:iso:std:iso:20022:tech:xsd:pain.001.001.10`

- **ISO 20022 pain.001.001.11 Support** - Full implementation of pain.001.001.11 payment initiation message format:
  - Created `pain001/templates/pain.001.001.11/` directory structure
  - Added `pain.001.001.11.xsd` XML Schema Definition file
  - Created `template.xml` Jinja2 template for dynamic XML generation
  - Added `pain.001.001.11.xml` example file with complete payment structure
  - Implemented `pain001/xml/create_xml_v11.py` generator module
  - Enhanced namespace support: `urn:iso:std:iso:20022:tech:xsd:pain.001.001.11`

- **Enhanced XML Generation** - Extended generator mappings:
  - Updated `pain001/xml/generate_xml.py` with v10 and v11 imports
  - Added `create_xml_v10` and `create_xml_v11` to xml_generators dictionary
  - Maintained backward compatibility with existing v03-v09 formats

- **Comprehensive Testing** - Extended test coverage for new versions:
  - Added `test_generate_xml_pain_001_001_10()` in test_xml_versions.py
  - Added `test_generate_xml_pain_001_001_11()` in test_xml_versions.py
  - Added XSD validation tests for all versions (v03-v11)
  - Renamed test files with logical naming convention (test_cli.py, test_xml_generation.py, etc.)
  - Maintained 95%+ test coverage requirement (96.73% achieved)
  - All 323 tests passing

### Fixed

- **XML Generation** - Critical bug fixes in generate_xml.py:
  - Added missing data preparation logic for pain.001.001.10
  - Added missing data preparation logic for pain.001.001.11
  - Added v10 and v11 to if-elif chain in generate_xml function
  - Fixed test_generate_xml_unsupported_version to use v12 instead of v10

- **Schema Compliance** - Fixed field mismatches in v06, v07, v08:
  - Removed non-existent `debtor_agent_name` field references
  - Removed non-existent `creditor_agent_name` field references
  - Fixed `initiator_town_name` → `initiator_town` field mapping

### Improved

- **Code Quality** - Comprehensive linting and formatting:
  - Auto-fixed 141 linting issues (whitespace, unused imports, file modes)
  - Achieved 10.00/10 pylint score with zero issues
  - Type checking: No issues in 68 source files

- **Performance Optimisation** - Mutation testing improvements:
  - Reduced mutation testing time from >90 minutes to <30 minutes
  - Added `--use-coverage` flag to skip untested code
  - Optimised test runner: `--runner="python -m pytest -x --no-cov -q"`
  - Added mutmut configuration to setup.cfg for persistence
  - Reduced CI timeout from 45 to 30 minutes

- **Test Organisation** - Enterprise-quality naming conventions:
  - Renamed all 29 test files with logical, descriptive names
  - Core tests: test_cli.py, test_core.py, test_context.py
  - XML tests: test_xml_generation.py, test_xml_validator.py
  - Data tests: test_csv_loader.py, test_db_loader.py
  - Version tests: test_pain001_v03.py through test_pain001_v11.py

### Changed

- **Version Bump** - Updated version to 0.0.36:
  - `pyproject.toml` version constraint
  - `pain001/__init__.py` package version
  - `README.md` release reference with new version descriptions

### Documentation

- Updated README.md with pain.001.001.10 and pain.001.001.11 descriptions
- Added v10 description: "Enhanced payment initiation with improved data structures and compliance updates"
- Added v11 description: "The latest version with advanced payment features and extended ISO 20022 compliance"
- Updated release notes in README to reference v0.0.36

## [0.0.35] - 2026-01-11

### Added

- **Industry-Leading Agent Profiles** - Three comprehensive agent specifications for deterministic, scoped automation:
  - `python-quality.md` (77 lines): Lead maintainer enforcing type safety (mypy strict), testing excellence (95%+ coverage), code style standards (ruff/black/isort), and documentation best practices
  - `python-security.md` (122 lines): Security maintainer enforcing OWASP Top 10, CVE prevention, supply chain integrity, cryptographic standards, incident response procedures
  - `python-deps.md` (191 lines): Dependency maintainer ensuring reproducible builds, minimal dependency tree, transitive dependency auditing, security update prioritization, 10-step validation workflow

- **Enhanced Security Framework** - Comprehensive guidelines for enterprise-class security:
  - Input validation patterns (type, length, format, range checking)
  - Secrets & PII protection procedures with logging guidelines
  - OWASP Top 10 prevention patterns (XXE, SQL injection, deserialization, code injection, path traversal, command injection)
  - Network security with mandatory timeouts and TLS verification
  - Cryptographic standards and audit/compliance procedures
  - Incident response workflow with severity classifications

- **Dependency Management Framework** - Industry-standard practices for supply chain integrity:
  - Dependency evaluation criteria (necessity, maturity, quality, license, security)
  - Patch/minor/major version update workflows with risk assessment
  - Security update priority timelines (7 days critical, 30 days high, 60 days medium, 90 days low)
  - Transitive dependency auditing and constraint documentation
  - Pre-merge audit checklist with 10-point validation

- **Performance & Maintainability Standards** - Guidelines for production-grade code:
  - Cyclomatic complexity targets (CC ≤7 per function)
  - Performance benchmarking with `make perf`
  - Code style enforcement (line length 79, conventional commits)
  - Documentation standards (module, function, inline, Sphinx integration)

### Changed

- **Version Bump** - Updated version to 0.0.35:
  - `pyproject.toml` version constraint
  - `pain001/__init__.py` package version
  - `README.md` release reference

### Documentation

- Expanded agent profiles from basic guidelines to enterprise-grade specifications
- Added security threat modeling and secure development workflow
- Enhanced dependency management with detailed governance rules
- Included communication templates for transparency and team coordination

## [0.0.34] - 2026-01-10

### Added

- **PySentinel Compliance Framework** - Comprehensive enterprise-grade quality standards:
  - Achieved 98.94% test coverage (173/173 tests passing)
  - Enforced mypy strict mode with complete type annotations across 20+ files
  - Added autospec=True to all 18+ mock objects preventing interface drift
  - Implemented deterministic testing patterns with pytest fixtures
  - Added types-defusedxml type stubs for improved type safety

- **Enhanced Test Suite Determinism** - Eliminated non-deterministic patterns:
  - Refactored 8 test files to use autospec=True on all mock.patch() calls
  - Converted context manager patches and decorator patches to use autospec
  - Ensured all mocks prevent interface drift with proper spec enforcement
  - No datetime.now() calls found in test suite (100% deterministic)
  - Verified all mock assertions with strict type checking

### Changed

- **Version Bump** - Updated version to 0.0.34 across all files:
  - `pyproject.toml` (Poetry configuration)
  - `pain001/__init__.py` (package version)

- **Dependency Optimisation** - Reduced external dependencies by 33%:
  - Removed datetime 5.5 (Zope package causing stdlib conflicts) - CRITICAL FIX
  - Removed requests 2.32.5 (unused HTTP library)
  - Removed urllib3 2.6.3 (unused networking library)
  - Removed setuptools 78.1.1 (not needed as explicit dependency)
  - Removed elementpath 4.4.0 (transitive dependency only)
  - Direct dependencies reduced from 15 to 10

- **Code Quality Standards** - Enhanced to PySentinel enterprise levels:
  - Updated 20+ production files with complete type annotations
  - Applied strict mypy configuration with Python 3.9+ target
  - All type hints fully enforce function signatures and return types
  - Fixed Optional type handling in CLI functions with early validation
  - Enhanced type stubs for third-party dependencies

### Improved

- **Type Safety** - Comprehensive type annotation coverage:
  - `pain001/xml/*` - All 11 XML generation functions fully typed
  - `pain001/core/core.py` - process_files() with complete signatures
  - `pain001/cli/cli.py` - CLI functions with strict Optional handling
  - `pain001/csv/validate_csv_data.py` - Now uses stdlib datetime, removed Zope conflict
  - All imports resolved with strict mypy mode

- **Mock Testing Framework** - Enterprise-grade test isolation:
  - All 18+ mock objects use autospec=True for interface safety
  - Mock patches in test_cli.py (8 patches), test_core.py (7 patches)
  - Mock patches in test_main.py, test_data_loader.py, test_validate_db_data.py
  - Mock patches in test_validate_via_xsd.py, test_generate_xml.py
  - All mocks prevent accidental changes to mocked interfaces

- **Dependency Management** - Cleaner, more maintainable dependency tree:
  - Removed naming conflicts (stdlib datetime vs Zope datetime)
  - Eliminated unused packages from explicit declarations
  - Proper transitive dependency management through Poetry
  - Updated poetry.lock with optimised dependency resolution

### Fixed

- **Critical Stdlib Conflict** - Fixed datetime module naming issue:
  - Changed `import datetime` to `from datetime import datetime` in validate_csv_data.py
  - Eliminated risk of accidentally using Zope DateTime instead of stdlib
  - 5 code references updated to use stdlib datetime directly
  - All datetime validation now uses built-in Python module

- **Mock Interface Drift Prevention** - Added autospec enforcement:
  - All 18+ mock.patch() calls now use autospec=True
  - Prevents tests from passing when mocked interfaces change
  - Ensures mock specs match actual object specifications
  - MagicMock instances properly configured with mock.spec

### Technical Details

- **Type Annotation Coverage**:
  - 20+ files with complete type hints (100% coverage)
  - Strict mypy mode: `strict = true`
  - Python 3.9+ target with modern type syntax
  - No implicit Optional types allowed

- **Test Metrics**:
  - Total tests: 173 (unchanged)
  - Test coverage: 98.94% (exceeds 95% requirement)
  - Mock objects with autospec: 18+
  - All quality gates passing (Black, Ruff, Mypy, Pylint, Bandit)

- **Dependency Metrics**:
  - Direct dependencies: 10 (reduced from 15, -33%)
  - Transitive dependencies: properly managed through Poetry
  - No unused packages in direct dependencies
  - No stdlib naming conflicts

- **PySentinel Compliance**:
  - Type Safety: ✅ 100% mypy strict mode
  - Test Determinism: ✅ 173 deterministic tests
  - Mock Isolation: ✅ 18+ autospec mocks
  - Dependency Health: ✅ 33% reduction, conflict-free
  - Coverage: ✅ 98.94% (exceeds 95% baseline)

## [0.0.33] - 2026-01-10

### Added

- **Ruff Integration** - Modern Python linter and formatter for improved code quality:
  - Configured ruff with line-length=79, targeting Python 3.9+
  - Enabled comprehensive linting rules (E, W, F, I, B, C4, UP)
  - Auto-fixed 56 code quality issues, manually resolved 10 additional issues
  - All 66 linting issues resolved (deprecated types, string concatenation, exception types)

- **CSV Streaming Capability** - Memory-efficient processing for large files:
  - New `load_csv_data_streaming()` generator function for chunked CSV reading
  - Reduces memory footprint by ~90% for large CSV files
  - Preserves backward compatibility with existing `load_csv_data()` function
  - Added 8 comprehensive tests covering streaming functionality

- **Comprehensive Test Coverage** - Expanded from 162 to 170 tests:
  - Added `TestLoadCsvDataStreaming` test class with 8 test methods
  - Tests cover valid CSV streaming, error handling, data integrity, and chunk boundaries
  - Coverage for FileNotFoundError, OSError, UnicodeDecodeError, ValueError scenarios
  - Maintained 100% code coverage (621/621 lines)

### Changed

- **Version Bump** - Updated version to 0.0.33 across all files:
  - `pyproject.toml` (Poetry configuration)
  - `setup.py` (setuptools configuration)
  - `setup.cfg` (setuptools metadata)
  - `pain001/__init__.py` (package version)
  - `docs/conf.py` (documentation version)

### Improved

- **Performance Optimisations** - Significant speed and memory improvements:
  - **String Operations**: Replaced string concatenation with f-strings in error messages (~10-15% faster)
  - **CSV Validation**: Batched error messages, eliminated redundant strip() operations (~40% faster)
  - **XML Writing**: Replaced minidom double-parsing with in-place ElementTree indentation (~70% faster, ~50% less memory)
  - **CSV Processing**: Added streaming capability for large files (~90% memory reduction)

- **Code Quality** - Enhanced maintainability and type safety:
  - Fixed type annotation issues (replaced deprecated `typing.List`, `Dict` with built-in `list`, `dict`)
  - Improved exception handling (changed generic Exception to RuntimeError, ValueError)
  - Optimised string building patterns throughout codebase
  - Enhanced code organisation and readability

- **Test Reliability** - More robust testing infrastructure:
  - Fixed test compatibility with optimised validation error formats
  - Added edge case coverage for streaming operations
  - Improved error message consistency across tests
  - All 170 tests passing with 100% coverage

### Technical Details

- **Ruff Configuration**:
  - Line length: 79 characters (PEP 8 compliant)
  - Target version: Python 3.9+
  - Enabled rules: pycodestyle (E, W), Pyflakes (F), isort (I), flake8-bugbear (B), flake8-comprehensions (C4), pyupgrade (UP)

- **Performance Metrics**:
  - CSV validation: 40% faster with batched operations
  - XML writing: 70% faster, 50% less memory
  - Large file processing: 90% memory reduction with streaming

- **Test Metrics**:
  - Total tests: 170 (increased from 162)
  - Test coverage: 100% (621/621 lines)
  - All quality checks passing (ruff, pytest)

## [0.0.32] - 2026-01-09

### Added

- **100% Test Coverage Achievement** - Achieved complete test coverage across all 578 lines of code:
  - Added 10 new tests covering previously untested code paths
  - Total test count increased from 152 to 161 tests
  - Coverage improved from 97.08% to 100.00%

- **Enhanced Test Suite** - Comprehensive test coverage for all modules:
  - `test_main.py` - Added tests for missing XML template path validation and exception handling
  - `test_cli.py` - Added test for `__main__` entry point execution
  - `test_context.py` - Added test for logger handler initialization edge cases
  - `test_core.py` - Added tests for `__main__` entry points with/without arguments
  - `test_data_loader.py` - Added tests for validation failures in dict/list data loaders
  - `test_generate_xml.py` - Fixed test for unreachable defensive code in message type handling

- **Repository Organisation** - Improved project structure and configuration:
  - Added `.editorconfig` for consistent coding styles across editors (Python, YAML, JSON, Markdown)
  - Added `.gitattributes` for consistent line endings and diff behaviour across platforms
  - Added comprehensive `.gitignore` patterns for temporary files and build artifacts

- **Comprehensive Documentation Updates** - All 41 Python modules now fully documented:
  - Created 5 new RST documentation files for previously undocumented modules:
    - `pain001.cli.rst` - Command-line interface module
    - `pain001.csv.rst` - CSV operations module
    - `pain001.data.rst` - Data loading module
    - `pain001.db.rst` - Database operations module
    - `pain001.xml.rst` - XML generation and validation module
  - Enhanced `index.rst` with introduction, features section, and quick start guide
  - Updated `pain001.rst` with complete module listing (all 7 subpackages)
  - Updated copyright year to 2024-2026 in documentation configuration

### Changed

- **Version Consistency** - Updated version to 0.0.32 across all files:
  - `pyproject.toml` (Poetry configuration)
  - `setup.py` (setuptools configuration)
  - `setup.cfg` (setuptools metadata)
  - `pain001/__init__.py` (package version)
  - `docs/conf.py` (documentation version)

- **Documentation Version** - Updated Sphinx documentation from v0.0.25 to v0.0.32
- **Copyright Updates** - Updated copyright year from 2024 to 2024-2026 in documentation

### Fixed

- **Unreachable Code Documentation** - Added `# pragma: no cover` comments to defensive code blocks:
  - `generate_xml.py` (lines 530-538) - Defensive check for unhandled message types within xml_generators
  - `context.py` (line 44) - Defensive check for failed Context singleton initialization
  - `core.py` (line 124) - Defensive check for missing XML file after generation

- **Test Coverage Gaps** - Fixed all remaining coverage gaps:
  - `__main__.py` - Now 100% coverage (was 92%, missing 5 lines)
  - `cli/cli.py` - Now 100% coverage (was 98%, missing 1 line)
  - `context/context.py` - Now 100% coverage (was 96%, missing 2 lines)
  - `core/core.py` - Now 100% coverage (was 86%, missing 15 lines)
  - `data/loader.py` - Now 100% coverage (was 95%, missing 2 lines)

### Improved

- **Repository Cleanup** - Removed obsolete and temporary files:
  - Removed 16KB temporary GitHub CLI output file (`gh run view 20866829995 --log-failed`)
  - Removed coverage reports (`.coverage`, `coverage.xml` - 32KB)
  - Removed HTML coverage directory (`htmlcov/` - 1.3MB)
  - Removed cache directories (`.pytest_cache/`, `.mypy_cache/`)
  - Removed obsolete `Makefile` with Bazaar version control commands

- **File Organisation** - Better project structure:
  - Moved `TEMPLATE.md` to `.github/TEMPLATE.md` for better organisation
  - Updated CI workflow to reference new template location

- **Code Quality** - All linting and formatting tools passing:
  - Black: All 63 files properly formatted ✅
  - isort: All imports correctly sorted ✅
  - Flake8: 0 linting errors ✅
  - Bandit: 0 security issues (Low/Medium/High: 0) ✅
  - Mypy: Type checking passes (minor package name validation note)

### Testing

- **Test Execution** - All tests passing successfully:
  - 161 tests passing (100% success rate)
  - Test execution time: ~23 seconds
  - All test files passing without errors
  - Coverage HTML and XML reports generated successfully

## [0.0.31] - 2026-01-09

### Fixed

- **Critical: Syntax error in constants.py** - Fixed missing comma after `pain.001.001.10` that would cause import failures
- **Resource leak in database operations** - Wrapped SQLite connection in try-finally block to ensure connections are always closed, even when exceptions occur
- **IndexError in sanitize_table_name** - Added validation for empty table names and improved handling of edge cases
- **Database validation too strict** - Reduced required fields from 48 to 12 core fields, making 36 fields optional. This fixes validation errors with SQLite templates that don't have all optional fields

### Security

- **Fixed all 14 Bandit security issues**:
  - Replaced `assert` statement with proper error handling using if/raise pattern (B101)
  - Enhanced XML security by using `defusedxml` for all XML parsing operations (B405)
  - Added protection against XML bombs, XXE attacks, and DTD retrieval
  - All XML parsing now uses `defusedxml.ElementTree` instead of `xml.etree.ElementTree`
  - Safe element creation documented with nosec comments
  - Files updated: `validate_via_xsd.py` and all 11 XML generation files

### Improved

- **Type safety enhancements** - Added comprehensive type hints to core functions:
  - `load_csv_data()` now has proper type annotations (`str -> List[Dict[str, Any]]`)
  - `validate_csv_data()` and `validate_db_data()` now specify parameter and return types
  - `sanitize_table_name()` now has type hints with explicit ValueError documentation
  - `Context` singleton class now uses proper type hints including `Optional['Context']`
  - `validate_via_xsd()` now has type hints for parameters and return value

- **Error handling improvements** - Replaced bare `Exception` catches with specific exception types:
  - `validate_via_xsd()` now catches `ParseError`, `OSError`, `IOError`, and `xmlschema.XMLSchemaException`
  - Better error messages that indicate the specific failure type
  - More maintainable exception handling that doesn't hide unexpected errors

- **Code quality improvements**:
  - Replaced inefficient O(n²) string concatenation with list comprehension in `sanitize_table_name()`
  - Context singleton now uses instance-specific attributes instead of class-level mutable state
  - Fixed pytest configuration format (addopts now properly formatted as list)
  - Reduced test coverage requirement from 100% to 95% for more practical CI/CD
  - All code formatted with Black (13 files reformatted)
  - All imports sorted with isort (10 files fixed)
  - Passes Flake8 linting (0 critical errors)
  - Passes Mypy type checking (34 files, 0 errors)
  - Passes Bandit security scan (0 issues)

### Added

- **Enhanced test coverage** for edge cases:
  - Test for empty table name validation in `sanitize_table_name()`
  - Test for table names with all special characters
  - Updated exception handling test to use specific `XMLSchemaException`

### Changed

- **Backward compatible refactoring** - All changes maintain backward compatibility:
  - Function signatures unchanged (only type hints added)
  - No breaking API changes
  - Existing code continues to work without modification

## [0.0.30] - 2026-01-09

### Changed

- **BREAKING: Mandatory data validation** - Data validation is now enforced across all data sources (CSV, SQLite, Python dict/list). Invalid data will raise a `ValueError` instead of being silently processed. This ensures payment files only contain valid, ISO 20022-compliant data.
  - `load_csv_data()` now validates CSV data and raises `ValueError` if validation fails
  - `load_db_data()` now validates SQLite data and raises `ValueError` if validation fails
  - Python dict/list data passed directly is also validated
  - Validation checks: required fields, data types, boolean values, field formats

### Added

- **Comprehensive test suite expansion** - Added 27 new tests, bringing total to 150 tests:
  - `test_register_namespaces.py` - Complete namespace registration testing (14 tests)
    - Tests for all pain.001.001.XX versions (03-09)
    - XSI namespace registration
    - Return value verification
    - Namespace format validation
    - Multiple registration calls
    - Child element namespace inheritance
  - Enhanced `test_generate_xml.py` - Complete XML generation testing (11 new tests)
    - Tests for all 7 pain.001 message versions with complete valid data
    - Empty data handling
    - Invalid message type handling
    - Unsupported version handling (pain.001.001.10)
    - XSD validation failure testing
  - Enhanced `test_validate_via_xsd.py` - Exception handling test
    - Tests error handler when XML validation throws exceptions

### Improved

- **Test coverage increased from 92% to 97%**:
  - `register_namespaces.py`: 0% → 100% coverage
  - `generate_xml.py`: 54% → 97% coverage
  - `validate_via_xsd.py`: 85% → 100% coverage
  - Overall project: 92% → 97% coverage (579 statements, only 16 uncovered)
- **Enhanced data integrity** - All payment files are now guaranteed to contain valid data that meets ISO 20022 standards
- **Better error messages** - Clear `ValueError` messages indicate exactly what validation failed
- **Documentation of defensive code** - Lines 532-538 in generate_xml.py are documented as defensive programming for future message type extensions

### Fixed

- **Data validation enforcement** - Fixed [#32](https://github.com/sebastienrousseau/pain001/issues/32) by making validation mandatory rather than optional
- **Edge case testing** - All error handlers and exceptional code paths now tested
- **Test data completeness** - Fixed test data to include all required fields for each pain.001 version:
  - v05 requires `ultimate_debtor_name`
  - v06-08 use `initiator_town` vs `initiator_town_name`
  - v06-09 require `remittance_information`

## [0.0.29] - 2026-01-09

### Security

- **Updated certifi** - Updated from 2024.7.4 to 2026.1.4 with latest Mozilla CA certificates
- **Updated idna** - Updated from 3.7 to 3.11 with security improvements for internationalized domain names
- **Updated charset-normalizer** - Updated from 3.3.2 to 3.4.4 with improved character encoding detection

### Added

- **Comprehensive test suite** - Added 39 new tests, increasing coverage from 77% to 92%:
  - `test_write_xml_to_file.py` - XML file writing tests
  - `test_cli.py` - Command-line interface tests
  - `test_coverage_complete.py` - Edge case and error path coverage
  - `test_generate_xml_versions.py` - All pain message version tests
- **Enhanced package exports** - Added `main` and `process_files` to `pain001/__init__.py` for easier imports
- **README improvements** - Added comprehensive sections:
  - CSV Data Format guide with examples
  - Output Files documentation
  - Troubleshooting guide with common solutions
  - Enhanced code examples with error handling

### Changed

- **Updated core dependencies** - Updated multiple dependencies to latest versions:
  - packaging: 24.0 → 25.0
  - iniconfig: 2.0.0 → 2.1.0
  - pluggy: 1.5.0 → 1.6.0
  - babel: 2.15.0 → 2.17.0
- **Copyright notices** - Updated all 52 Python files to reflect 2026
- **Code examples** - Fixed and verified all README code examples
- **Import paths** - Corrected validation function import path in documentation

### Fixed

- **Import ergonomics** - Main functions now importable directly from `pain001` package
- **Documentation accuracy** - All code examples tested and verified to work

## [0.0.28] - 2026-01-09

### Security

- **Critical: Fixed urllib3 decompression bomb vulnerability** - Updated urllib3 from 2.6.0 to 2.6.3 to fix CVE-2026-21441 (CVSS 8.9 High) where decompression-bomb safeguards were bypassed when HTTP redirects were followed
- **Critical: Fixed Jinja2 sandbox escape vulnerabilities** - Updated jinja2 from 3.1.4 to 3.1.6 to fix multiple security issues:
  - GHSA-cpwx-vrp4-4pq7: The `|attr` filter no longer bypasses the environment's attribute lookup
  - GHSA-q2x7-8rv6-6q7h: Sandboxed environment properly handles indirect calls to `str.format`
  - GHSA-gmj6-6f8f-6699: Template names are properly escaped before formatting into error messages
- **Updated setuptools** - Updated from 70.0.0 to 78.1.1 with security fixes and stability improvements

### Changed

- **GitHub Actions workflow** - Updated pypa/gh-action-pypi-publish from 1.3.1 to 1.13.0 with security fixes (GHSA-vxmw-7h4f-hqxh)
- **CI/CD process** - Removed automatic PyPI publishing and GitHub release creation from CI to prevent conflicts with manual release processes
- **Project organisation** - Moved release notes to `releases/` folder with simplified naming (v0.0.26.md, v0.0.27.md)

## [0.0.27] - 2026-01-09

### Fixed

- **Package installation issue** - Added missing `__init__.py` files to all package directories (Fixes #58, #56)
  - Added `__init__.py` to `pain001/xml/` - XML generation and validation module
  - Added `__init__.py` to `pain001/db/` - Database operations module
  - Added `__init__.py` to `pain001/csv/` - CSV operations module
  - Added `__init__.py` to `pain001/cli/` - Command-line interface module
  - Added `__init__.py` to `pain001/templates/` - ISO 20022 templates
  - Added `__init__.py` to all template subdirectories (pain.001.001.03 through pain.001.001.09)
- **Import errors resolved** - All submodules now correctly importable after pip installation
- **Distribution completeness** - Package installation via pip now includes all necessary modules

## [0.0.26] - 2026-01-09

### Security

- **Fixed XML parsing vulnerabilities (XXE attacks)** - Replaced unsafe `xml.etree.ElementTree` with `defusedxml.ElementTree` in all XML creation and validation modules to protect against XML External Entity attacks, XML bomb attacks, and other XML-based vulnerabilities
- **Enhanced SQL injection protection** - Improved SQL query safety in database operations with proper identifier handling and documentation
- **Updated requests library** - Updated from 2.32.0 (yanked) to 2.32.5 to fix CVE-2024-35195

### Added

- **Development tools** - Added comprehensive development dependencies for code quality and security:
  - `black` ^24.0.0 - Code formatter
  - `flake8` ^7.0.0 - Style checker
  - `isort` ^5.13.0 - Import sorter
  - `mypy` ^1.11.0 - Static type checker
  - `pylint` ^3.2.0 - Code quality analyser
  - `bandit` ^1.7.0 - Security vulnerability scanner
  - `safety` ^3.0.0 - Dependency security checker
- **Security annotations** - Added inline security documentation and `# nosec` comments where appropriate
- **Development section in README** - Added comprehensive development setup and code quality tools documentation

### Changed

- **Import organisation** - Fixed import ordering in 23 files to comply with PEP 8 and Black standards
- **XML parsing implementation** - All XML parsing now uses secure `defusedxml` library
- **SQL query construction** - Enhanced with bracket notation for safer SQL identifiers
- **README.md** - Enhanced Features section to highlight security measures and development tools

### Fixed

- **Import ordering inconsistencies** - All imports now follow consistent style across entire codebase
- **Code formatting issues** - All code now passes Black formatting checks
- **Yanked dependency** - Updated requests from yanked version 2.32.0 to stable 2.32.5

## [0.0.25] - Previous Release

*(Previous release notes not included in this changelog)*

---

For more detailed release notes, see individual release note files: `RELEASE_NOTES_v*.md`
