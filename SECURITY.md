<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->

# Security Policy

## Supported versions

Security patches are issued for the releases marked as receiving fixes
in the table below; older 0.0.x versions do not receive them.

| Version | Status | Receives security fixes? |
| :--- | :--- | :--- |
| `0.0.98` (latest) | Current | ✅ Yes |
| `0.0.97` | Prior | ✅ Yes |
| `0.0.96` | Prior | ✅ Yes |
| `0.0.95` | Prior | ✅ Yes |
| `0.0.94` | Prior | ✅ Yes |
| `0.0.93` | Prior | ✅ Yes |
| `0.0.92` | Prior | ✅ Yes |
| `0.0.91` | Prior | ✅ Yes |
| `0.0.90` | Prior | ✅ Yes |
| `0.0.89` | Prior | ✅ Yes |
| `0.0.88` | Prior | ✅ Yes |
| `0.0.87` | Prior | ✅ Yes |
| `0.0.86` | Prior | ✅ Yes |
| `0.0.85` | Prior | ✅ Yes |
| `0.0.84` | Prior | ✅ Yes |
| `0.0.83` | Prior | ✅ Yes |
| `0.0.82` | Prior | ✅ Yes |
| `0.0.81` | Prior | ✅ Yes |
| `0.0.80` | Prior | ✅ Yes |
| `0.0.79` | Prior | ✅ Yes |
| `0.0.78` | Prior | ✅ Yes |
| `0.0.77` | Prior | ✅ Yes |
| `0.0.76` | Prior | ✅ Yes |
| `0.0.75` | Prior | ✅ Yes |
| `0.0.74` | Prior | ✅ Yes |
| `0.0.72` | Prior | ✅ Yes |
| `0.0.71` | Prior | ✅ Yes |
| `0.0.70` | Prior | ✅ Yes |
| `0.0.69` | Transitional legacy support | ✅ Yes — existing support retained pending announced withdrawal |
| `0.0.68` | Transitional legacy support | ✅ Yes — existing support retained pending announced withdrawal |
| `≤ 0.0.67` | Old | ❌ No — upgrade |

Pre-1.0 deprecation runway: at least 6 weeks between announcing
end-of-support for a 0.0.x release and the next coordinated release.
1.0+ runway: at least 6 months.

The transitional row preserves the previous support commitment; correcting
the omitted prior release does not silently withdraw support.

## Accepted security exceptions

Accepted risks are recorded in [the exception registry](docs/security-exceptions.json).
Alerts #194, #199, #205 and #221 were first accepted by the maintainer on
2026-09-25 and re-accepted on 2026-10-26. They require review by
**2026-12-23**, and expire on **2026-12-24**.
CI and release preflight fail on a missed review or expiry. Renewal requires
explicit maintainer acceptance; passing tests does not resolve these risks.

## Reporting a vulnerability

**Do not open a public issue for security reports.**

Use one of the following private channels, in this order of
preference:

1. **GitHub Private Vulnerability Reporting**
   <https://github.com/sebastienrousseau/pain001/security/advisories/new>
   (the maintainers are notified automatically; do this first)
2. **Email**: `security@pain001.com` (PGP available on request)
3. **Direct message** to a maintainer listed in
   [MAINTAINERS.md](MAINTAINERS.md)

Please include:

- A description of the vulnerability and its potential impact
- A minimal reproducer (preferably a failing test case)
- The version(s) affected (`python -c "import pain001; print(pain001.__version__)"`)
- Any proposed remediation, if known

These are goals, not guarantees: Pain001 is maintained in a personal
capacity, with no SLA and no out-of-hours cover (see the
[maintenance policy](docs/maintenance-policy.md)).

**Acknowledgement**: the goal is within 5 working days.
**Triage**: a severity assessment and remediation plan after
acknowledgement.
**Fix windows** (best effort): critical 7 days, high 30 days, medium 60
days, low best-effort. The clock starts at triage, not at report.

We publish a CVE through GitHub Security Advisories (the GitHub
Advisory Database mirrors into OSV/PyPI) when the issue is fixed.
Reporters are credited unless they ask to remain anonymous.

## Security posture

### Input handling

- **XML parsing** (`pain.002`, `camt.053` inbound) is routed through
  [`defusedxml`](https://pypi.org/project/defusedxml/); XXE,
  billion-laughs, and external-entity resolution are rejected.
- **Path handling** uses a path validator (`pain001.security.path_validator`)
  that blocks traversal outside permitted directories. The
  REST API output directory is gated against the cwd and the system
  tmpdir only.
- **Schema validation** is mandatory. Output that does not validate
  against the official XSD is never written as a success.
- **Amounts** are `decimal.Decimal` end-to-end. Control sums
  (`CtrlSum`, `NbOfTxs`) are recomputed from the data, never echoed
  from input.
- **ISO 20022 charset guard** transliterates accented Latin and
  refuses characters outside the permitted set; the `sepa-b2b`
  profile additionally enforces FRST/RCUR sequence types and a
  mandatory creditor identifier.

### Template + Jinja safety

- XML templates render through a sandboxed Jinja environment.
- Filesystem-expanding Jinja directives (`include`, `import`,
  `extends` against arbitrary paths) are blocked. Bundled templates
  live under `pain001/templates/<message_type>/` and are guard-railed
  against template/XSD-version drift.

### Secrets handling

- The library ships no credentials, tokens, or example IBANs that
  resolve to real accounts.
- Structured logging redacts IBAN / BIC / name fields by default
  (`pain001.logging_schema.redaction`). In the library and CLI,
  schema and XSD validation errors carry the rule and the field path,
  not the value. Scheme-rule findings quote the rejected code, currency
  or amount (for example `SEPA requires EUR currency (got USD)`) so the
  fix is clear, and the structural BIC check quotes the BIC it rejects;
  IBAN findings give lengths and checksums, not the IBAN.
- The REST API's `PAIN001_API_KEY` is read from the environment,
  not from disk; tokens never persist beyond the process.

### Network surface

The REST API ships with:

- Bearer-token auth gated on `PAIN001_API_KEY`. Without a key every
  endpoint is unauthenticated, so `pain001 serve` refuses a
  non-loopback bind unless the operator opts in with `--insecure` or
  `PAIN001_ALLOW_INSECURE=1` (`pain001/cli/_serve.py`). A server
  started with `uvicorn` directly cannot see its bind address and logs
  a warning instead (`pain001/api/auth.py`).
- Configurable rate limiting (`PAIN001_RATE_LIMIT`) with both an
  in-process default and a Redis-backed distributed backend
  (`pain001[redis]`) so caps survive multi-replica deployments.
- A versioned `/api/v1/*` surface; the unversioned `/api/*` alias
  is retained for backwards compatibility but **will be deprecated
  in v0.1**.
- Async-job state can be stored in-process (default), on disk
  (`PAIN001_JOB_STORE_DIR`, files `0600` in a `0700` directory), or in
  Redis (`PAIN001_JOB_STORE_URL`). No backend exposes job data over the
  network beyond the REST endpoints' bearer-gated paths. Pending plus
  running jobs are capped (`PAIN001_MAX_ACTIVE_JOBS`, default 100) and
  finished jobs past the retention count are deleted from the store.
- Request bodies are capped (`PAIN001_MAX_BODY_BYTES`, default 21 MiB)
  and refused with `413` before parsing.
- `/metrics` takes the API key (or its own `PAIN001_METRICS_TOKEN`)
  whenever one is set. Payment volume per currency is not recorded
  unless `PAIN001_METRICS_PAYMENT_VOLUME=1`.
- Row errors in REST responses mask IBAN, BIC, account and name values
  (first and last four characters, or `[REDACTED]` for names), with the
  same rules as the log redactor.

### Dependency hygiene (CI-enforced on every commit)

| Tool | Scope | Cadence |
| :--- | :--- | :--- |
| **`pip-audit`** (migrated from `safety` in v0.0.53) | OSV + PyPI advisory feed against `poetry.lock` | every push + PR + daily cron |
| **Bandit** | Static analysis of Python source | every push + PR |
| **CodeQL** | GitHub-managed semantic analysis | every push + PR |
| **Dependabot** | Dependency PRs + advisory notifications | continuous |
| **License audit** | `pip-licenses` SPDX manifest in CI | every push + PR + per release |
| **SBOM** | CycloneDX (JSON + XML) attached to every GitHub Release | per tag |

The `make sec` target runs the same scanners locally so developers
get the same signal CI does.

### Supply chain

- **PyPI Trusted Publishing** (OIDC, no long-lived tokens) for all
  five packages in the coordinated suite.
- **Sigstore attestations** generated for every wheel + sdist
  uploaded via `pypa/gh-action-pypi-publish`.
- **Multi-arch Docker image** at `ghcr.io/sebastienrousseau/pain001`
  built with `docker/build-push-action` provenance attestations
  (SLSA Level 3-equivalent for the build step).
- **Signed git tags**: every release tag is signed with the
  maintainer's SSH key (verifiable with
  `git tag --verify v0.0.53`).
- **No `--no-verify` or `--allow-unverified` shortcuts** are used
  in any release workflow.

## Cryptography status

Cryptography is optional and delegated to established libraries:

- **XML signing**: `sign_xml_document` (CLI `--xml-sign-key`,
  `--xml-sign-alg`) applies a W3C XML-DSig enveloped signature with
  RSA-SHA256, RSA-PSS or ECDSA (P-256, P-384) through the `sign` extra
  (`cryptography`, `lxml`). `verify_signature` (CLI
  `pain001 verify-signature`) checks one against a trust anchor, the
  signer's certificate or public key, with exclusive C14N 1.0 and an
  allow-list of algorithms; without an anchor it runs only when asked
  (`trust_embedded_cert=True`, `--trust-embedded-cert`), as an
  integrity check. An embedded X.509 certificate is carried in
  `<KeyInfo>`; its chain and validity are not checked.
  Since 0.0.84, `verify_xml_signature` without `public_key_pem` or
  `cert_pem` raises `ValueError` instead of trusting the embedded
  certificate.
- **Encrypted input**: `.gpg` / `.asc` data files are decrypted with
  the `gpg` extra (`python-gnupg` and the system GnuPG).
- **SFTP authentication**: `pain001 upload` uses SSH keys, OpenSSH
  certificates or the SSH agent through the `upload` extra
  (`paramiko`).

pain001 does not encrypt generated files, implement its own
cryptographic primitives, or hash passwords.

## Continuous integration

Every push to `main` and every PR runs the full quality gate:

- `make lint` — ruff + ruff format + pydoclint + interrogate
- `make type` — `mypy --strict`
- `make test` — `pytest --cov-fail-under=100`
- `make sec` — bandit + pip-audit
- Docker image build + multi-arch publish to GHCR (on tag pushes)

Release tags additionally fire:

- PyPI publish via OIDC trusted publishing
- SBOM generation + upload as Release assets
- Sigstore attestations for sdist + wheel

## Threat model — what this library is *not*

- **Not a HSM substitute.** Don't store unencrypted IBANs or
  account numbers on disk for longer than the validation pass.
- **Not a bank connectivity service.** The optional `upload` extra provides
  explicit SFTP delivery with trusted host keys and staged publication.
  Operators supply credentials and the bank's endpoint; delivery does not
  prove bank acceptance or settlement. EBICS and bank APIs are not provided.
- **Not a settlement engine.** XSD-valid does not mean the bank
  will accept the file (different settlement systems have different
  business rules; the `--scheme` rulebook flag covers SEPA, a set of
  domestic and cross-border rails, and purpose-code mandates, all
  listed in [SCHEMES.md](SCHEMES.md)).

## Contact

- **GitHub Private Vulnerability Reporting (preferred):**
  <https://github.com/sebastienrousseau/pain001/security/advisories/new>
- **Email:** `security@pain001.com`
- **GitHub Issues (non-security questions):**
  <https://github.com/sebastienrousseau/pain001/issues>
