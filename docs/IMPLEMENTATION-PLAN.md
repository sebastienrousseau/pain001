<!-- SPDX-License-Identifier: Apache-2.0 OR MIT -->
<!--
Implementation plan template. Global rules: see ~/Code/AGENTS.md (section 13,
"Implementation Plans") and ~/Code/REPO-STANDARD.md (the rubric for the
Repository Standard table in section 5).
-->

# pain001 - Plan

**Deterministic ISO 20022 validation and lockstep engineering across fourteen repositories are firmly established; completing pending registry publications, continuous ClusterFuzzLite gates and external co-maintainer review stand between pain001 and 10.**

This audit covers `sebastienrousseau/pain001` at `8929c93` (release `v0.0.96`, preparing `v0.0.97`) and its thirteen lockstep companion repositories on 2026-12-11 against `standards` v0.0.19, `REPO-STANDARD.md`, `MCP-SERVER-STANDARD.md` and `WEBSITE-STANDARD.md`. The Engineering Scorecard averages **8.0 / 10** today and the Repository Standard averages **8.4 / 10** after the `v0.0.97` standards rollout. Remaining gaps to 10 are completing the six pending `v0.0.96` / `v0.0.97` companion release tags, tightening mutation efficacy variance toward 90%, adding inbound twin deserialisation, and recruiting a second maintainer to lift the solo-review ceiling.

| Field | Value |
| --- | --- |
| Status | Accepted |
| As of | 2026-12-11 |
| Baseline | `sebastienrousseau/pain001` at `8929c93`, release `v0.0.96`; `v0.0.97` prepared on `feat/v0.0.97` |
| Family | `pain001`, `pain001-fast`, `pain001-loader-mt101`, `pain001-loader-xlsx`, `pain001-lsp`, `pain001-mcp`, `pain001-mockbank`, `pain001-plugin-template`, `pain001-sdk-cpp`, `pain001-sdk-dotnet`, `pain001-sdk-go`, `pain001-sdk-java`, `pain001-sdk-rust`, `pain001.github.io` |
| Owner | Sebastien Rousseau |
| Next review | 2027-01-10 or the `v0.0.98` release, whichever comes first |
| Plan version | 2 (history in section 14) |
| View | <https://claude.ai/artifact/DGfkAAC22pEyju44kskoo7> |

**Key Figures:**

| Figure | Value | Source |
| --- | --- | --- |
| Engineering average | 8.0 / 10 | Section 5, scored 2026-12-11 |
| Repository Standard average | 8.4 / 10 | Section 5, scored 2026-12-11 against `REPO-STANDARD.md` |
| Coverage and schema corpus | 100.0% line and branch floor; 100.0% XSD coverage across 13 bundled schemas | `pyproject.toml` `--cov-fail-under=100`, `scripts/corpus_coverage.py --strict`, 2026-12-11 |
| Lockstep family scope | 14 repositories | `docs/ecosystem.json`, verified 2026-12-11 |

**Engineering Scorecard:**

| Category | Score | Gap to 10 |
| --- | --- | --- |
| Architecture and Features | 8 | 2 |
| Performance and Resources | 7 | 3 |
| Security and Supply Chain | 8 | 2 |
| Verification and Reliability | 9 | 1 |
| Product, DX and Observability | 8 | 2 |
| **Average** | **8.0** | |

Scored by Antigravity on 2026-12-11 from the repository and live GitHub evidence below; not re-scored by the maintainer.

## 1. Status

### Status on 2026-12-11

`v0.0.97` is prepared on `feat/v0.0.97` across `pain001` and its thirteen companion repositories to align the entire ecosystem with `standards` v0.0.19 at L3 compliance. Core `pain001` adds this in-repository family plan (`docs/IMPLEMENTATION-PLAN.md`), `.compliance.yml` (`tier: L3`), ClusterFuzzLite PR fuzzing with deterministic seed-corpus replay in `make check`, an AST public-API breakage checker (`make api`), a committed dependency baseline (`dependency-baseline.json`), Unix `GNUmakefile` installation with generated manpage and shell completions, canonical `PR-TEMPLATE.md`, `cloudcdn.pro` README demo asset links, and author attribution links across every built HTML documentation page. `pain001-mcp` consolidates rare read-only inspection tool pairs down to 25 tools or fewer per `MCP-SERVER-STANDARD.md` section 4, and open Dependabot updates on `pain001-mockbank` and `pain001-lsp` are folded into their `feat/v0.0.97` branches.

| Measure | Value | How It Was Measured |
| --- | --- | --- |
| Release | `v0.0.96` on 8 members (2026-12-06 to 2026-12-08); 6 companions at `v0.0.95` awaiting tag or approval; `v0.0.97` prepared on `feat/v0.0.97` | `python3 scripts/check_ecosystem.py`, `gh release list`, 2026-12-11 |
| Default branch CI | Core gates green at `8929c93`; `Suite Consistency` red until the 6 pending tags complete; `pain001-sdk-java` `Docs` fixed on `feat/v0.0.97` | `gh run list --branch main`, 2026-12-11 |
| Open alerts | 0 Dependabot, 0 code scanning, 0 secret scanning across all 14 repositories | `gh api repos/sebastienrousseau/<repo>/{dependabot,code-scanning,secret-scanning}/alerts?state=open`, 2026-12-11 |
| Open issues and PRs | 0 open issues across all 14 repositories; 8 Dependabot PRs (`pain001-lsp` #142-#143, `pain001-mockbank` #74-#79) folded into `feat/v0.0.97` | `gh issue list`, `gh pr list`, 2026-12-11 |
| OpenSSF Scorecard | 8.4 on `pain001` (recorded at `v0.0.96`); solo-maintainer ceiling on `Code-Review` | `pain001.github.io/data/claims.yml` verified 2026-12-08 against `api.securityscorecards.dev` |
| Coverage | 100.0% line and branch enforced floor | `make test` (`--cov-branch --cov-fail-under=100`), 2026-12-11 |

| Item | State | Evidence | What Is Left |
| --- | --- | --- | --- |
| P0.1 Complete suite publication parity | Next | `scripts/check_ecosystem.py`, handover script `/tmp/pain001/complete-v0.0.96.sh` and `v0.0.97` rollout | Owner merges `feat/v0.0.97` PRs and pushes signed tags |
| P0.2 Align all 14 repositories to `standards` v0.0.19 L3 | Partial | `feat/v0.0.97` branches across all 14 repositories + `cloudcdn.pro` worktree | Merge `cloudcdn.pro` asset PR and the 14 `feat/v0.0.97` PRs |
| P0.3 Consolidate `pain001-mcp` surface to 25 tools or fewer | Partial | `pain001-mcp` `feat/v0.0.97` branch and `glama.json` | Publish `v0.0.97` and re-sync Glama release |
| P0.4 Fold open Dependabot PRs and fix `pain001-sdk-java` Docs | Partial | `pain001-mockbank`, `pain001-lsp` and `pain001-sdk-java` `feat/v0.0.97` branches | Merge PRs and close superseded Dependabot PRs |
| P1.1 Inbound twin deserialisation (ADR-0005 Phase D) | Open | Outbound twins and faces shipped in `v0.0.69` and `v0.0.78` | Build inbound parser, loss/rejection report and round-trip corpus tests |
| P1.2 Raise mutation floor from 85% to 90% | Open | `Makefile` `MUTATION_FLOOR ?= 85`, `mutation-baseline.json` | Eliminate test order/timing variance and kill remaining XML/corpus survivors |
| P1.3 External plugin-author contract validation (#179) | Open | `pain001/plugins/`, `pain001-plugin-template` | Independent external plugin author validation before freezing `1.0` contract |
| P2.1 Differential bank-guideline conformance harness | Open | `pain001/schematron/`, `pain001/corpus/` | Opt-in offline differential harness against licensed bank MyStandards packages |

**Next:** Merge the `cloudcdn.pro` demo-asset PR and the `v0.0.97` Wave 1 release PRs (`pain001` core first), tag `v0.0.97`, then complete Wave 2 PyPI floor bumps and verify `make ecosystem-check` returns 0 across all 14 repositories.

### Earlier Status

- 2026-12-08: `v0.0.96` published on core and 7 companions; `docs.pain001.com` and `pain001.com` migrated to Cloudflare Workers static assets.
- 2026-11-15: Fast mutation floor raised from 80% to 85%; five typed REST SDKs (`go`, `java`, `rust`, `dotnet`, `cpp`) joined lockstep at `v0.0.88`.
- 2026-10-26: Existing-file checks (`pain001 check`, SARIF, GitHub Action) and trust-anchor XML-DSig verification shipped (`v0.0.82` to `v0.0.84`); scaffold, native extension and website joined lockstep at `v0.0.82`.

## 2. Decisions

### Open

| ID | Question | Options | Recommendation | Blocks |
| --- | --- | --- | --- | --- |
| D1 | Recruit a second maintainer with independent review and release authority? | Onboard a co-maintainer from adopters; remain solo maintainer with zero-review branch protection documented | Recruit one co-maintainer to lift the OpenSSF Scorecard `Code-Review` ceiling and bus-factor risk | Ceiling in section 5 |
| D2 | Scope of inbound twin deserialisation (ADR-0005 Phase D)? | ISO 20022 RA 2025 JSON twins only first; ISO twins plus UK Open Banking and Berlin Group payloads together | Ship ISO 20022 JSON twins first with strict lossless round-trip guarantees, then Open Banking faces in the following release | P1.1 |
| D3 | Promote `pain001-fast` ABI3 wheels to PyPI alongside GitHub Releases? | Publish `pain001-fast` to PyPI with trusted publishing; keep GitHub Releases only while experimental | Keep GitHub Releases until differential benchmark and fuzz parity over 10M inputs are recorded in `docs/BENCHMARKS.md` | P1.4 |

### Made

| ID | Decision | Date | Effect on the Plan |
| --- | --- | --- | --- |
| D4 | Open and bump the 14-repository suite to `0.0.97` on `feat/v0.0.97` (two-wave lockstep for PyPI consumers of core) | 2026-12-11 | Sets `v0.0.97` as the standards alignment release across all 14 repositories (P0.1, P0.2) |
| D5 | Consolidate rare read-only tool pairs in `pain001-mcp` down to 25 tools or fewer immediately | 2026-12-11 | Executes P0.3 in `v0.0.97` with `DEPRECATIONS.md` mapping so Glama Coherence `Tool Count` clears the 25-tool threshold |
| D6 | Declare and enforce Tier `L3` in `.compliance.yml` across all 14 ecosystem repositories | 2026-12-11 | Adds `GNUmakefile`, ClusterFuzzLite, reproducible build checks, API compatibility checks, `pkg/` recipes and devcontainer smoke jobs across the family (P0.2) |
| D7 | Serve all README logos and versioned demo GIFs (`demo-0.0.97.gif`) from `cloudcdn.pro` | 2026-12-11 | Stages all 14 demo GIFs in a clean `cloudcdn.pro` worktree and removes `raw.githubusercontent.com` images from every family README (P0.2) |
| D8 | Serve `pain001.com` and `docs.pain001.com` from Cloudflare Workers static assets | 2026-12-08 | Shipped in `pain001.github.io` #122 and `pain001` #442 |

## 3. Snapshot

**What it does.** `pain001` generates and validates ISO 20022 payment initiation messages (`pain.001.001.03` through `.13` and `pain.008.001.02` / `.08`) from CSV, SQLite, JSON, JSON Lines, Parquet and plugin inputs. Every generated document uses `Decimal` arithmetic end to end, sanitises text and formula-injection vectors, checks IBAN mod-97, BIC and LEI digits, and validates rendered XML against the official ISO 20022 XSD (plus optional EPC/CBPR+/FedNow Schematron rulebooks, 18 rail profiles, CEL policies, BAH headers and XML-DSig signatures) before writing bytes. Key architectural invariants live in `docs/adr/0001-monotonic-versioning-and-suite-lockstep.md` through `0012-verify-signatures-against-a-trust-anchor.md`.

**Stack.** Python 3.11 or newer (3.12 development environment, Poetry lockfile), Click CLI (`pain001`), FastAPI REST surface (`pain001[api]`), FastMCP/MCP and `pygls` LSP surfaces, 13 bundled XSD template packages, 300+ test modules enforcing a 100% line and branch coverage floor, `mypy --strict`, `ruff`, `interrogate` (100%), `pydoclint`, `bandit`, `pip-audit`, `mutmut` (85% floor), ClusterFuzzLite/Atheris, and 19 GitHub Actions workflows.

**Family.** Fourteen lockstep repositories:

- `pain001` (`v0.0.96`, `v0.0.97` prepared): core Python library, CLI, REST API, GitHub Action and container.
- `pain001-fast` (`v0.0.96`, `v0.0.97` prepared): experimental Rust/PyO3 native IBAN, BIC and charset validation extension.
- `pain001-loader-mt101` (`v0.0.96`, `v0.0.97` prepared): SWIFT MT101 to `pain.001` flat-record loader plugin.
- `pain001-loader-xlsx` (`v0.0.96`, `v0.0.97` prepared): `.xlsx` and `.xlsm` Excel payment loader plugin.
- `pain001-lsp` (`v0.0.96`, `v0.0.97` prepared): Language Server Protocol server and VS Code extension for payment files.
- `pain001-mcp` (`v0.0.95` live, `v0.0.97` prepared): standalone Model Context Protocol server for AI agents.
- `pain001-mockbank` (`v0.0.96`, `v0.0.97` prepared): synthetic SFTP bank-response test service generating `pain.002` replies.
- `pain001-plugin-template` (`v0.0.96`, `v0.0.97` prepared): Cookiecutter scaffold for external loader, validator and scheme plugins.
- `pain001-sdk-cpp` (`v0.0.95` live, `v0.0.97` prepared): C++20 REST API client tested against the conformance kit.
- `pain001-sdk-dotnet` (`v0.0.95` live, `v0.0.97` prepared): .NET REST API client tested against the conformance kit.
- `pain001-sdk-go` (`v0.0.95` live, `v0.0.97` prepared): Go REST API client tested against the conformance kit.
- `pain001-sdk-java` (`v0.0.95` live, `v0.0.97` prepared): Java 21 REST API client tested against the conformance kit.
- `pain001-sdk-rust` (`v0.0.95` live, `v0.0.97` prepared): Rust REST API client tested against the conformance kit.
- `pain001.github.io` (`v0.0.96`, `v0.0.97` prepared): `pain001.com` website and Pyodide browser playground on Cloudflare Workers.

**The plan.** Prior planning lived in `ROADMAP.md` (last metric snapshot at `v0.0.72`) and the external artifact indexed in `standards/docs/PLANS.md`. Plugin substrate, CEL rules, `suggest_record_fix`, SFTP upload, `mockbank`, the 100% XSD coverage corpus, outbound JSON twins/faces, signature verification and the five REST SDKs are shipped; inbound twin import, mutation-floor tightening and external co-maintainership remain open.

### Drift Between the Plan and the Code

| Plan Says | Code or Repository Says | Action |
| --- | --- | --- |
| `ROADMAP.md:184` lists `MUTATION_FLOOR` at 80% with target `>=85%` | `Makefile:143` already enforces `MUTATION_FLOOR ?= 85` (raised 2026-11-15) | Resolved here; P1.2 targets 90% |
| `ROADMAP.md:247` snapshot counts 5 companion packages at `v0.0.72` | `docs/ecosystem.json` governs 14 lockstep repositories at `v0.0.96` | Resolved here; `ROADMAP.md` carries superseded banner |
| `standards/docs/PLANS.md` indexes `pain001 - Plan` | `docs/IMPLEMENTATION-PLAN.md` was absent from `sebastienrousseau/pain001` | Resolved by committing this file in `v0.0.97` (F2) |
| Suite lockstep rule requires identical live release tags across all 14 members | 6 companions (`pain001-mcp` and the 5 SDKs) remained at `v0.0.95` on GitHub Releases while core reached `v0.0.96` | Fixed forward via handover script and `v0.0.97` release audit (F1) |

## 4. Commercial Lens

| Pillar | Answer |
| --- | --- |
| What | Open-source Apache-2.0 OR MIT core and companion suite for deterministic, air-gapped ISO 20022 payment file generation and validation. No paid tier, SaaS telemetry or commercial upsell exists today (`SUPPORT.md`); any future commercial boundary would be bank-specific MyStandards conformance packs or enterprise SLA support outside the open core. |
| Why us | End-to-end determinism across all 11 `pain.001` and 2 `pain.008` editions, 100% XSD branch corpus, byte-exact golden files, SLSA Level 3 provenance, downloadable bank reviewer evidence pack, MCP/LSP agent surfaces and five conformance-tested REST SDKs. |
| Why now | SWIFT CBPR+ cross-border coexistence ended November 2025, EPC SEPA structured-address mandates tighten through November 2026, and FedNow / CHAPS ISO 20022 enhanced-data rules push corporate treasuries off brittle bespoke XML templates in 2026-2027. |
| Why this investment | Hardening supply-chain trust, continuous fuzzing, lockstep publication reliability and bidirectional JSON twins removes the procurement and audit blockers regulated treasury teams hit first, displacing speculative UI or bank-dialect transport work. |
| Expected returns | Measured by monthly PyPI downloads (11,913 over 30 days as of 2026-12-08), zero post-release advisory or publication-drift incidents, external plugin adoption (#179), and recruitment of a second maintainer. |

**Not in scope commercially:** Hosted payment processing, bank credentials handling, telemetry collection, feature-crippling the Apache-2.0 OR MIT core, or bundling bank-restricted MyStandards guidelines inside the public tree.

### The 2027 Horizon

- **Structured postal addresses become mandatory.** Hybrid and structured address enforcement across SWIFT CBPR+ and EPC SEPA rulebooks (effective November 2026 onward) makes legacy unstructured `AdrLine`-only `pain.001.001.03` pipelines fail bank ingress, driving migration to `pain.001.001.09`+ and `pain001.migrate`.
- **AI agents enter treasury pre-validation.** Treasury and ERP teams increasingly wire MCP tools (`pain001-mcp`) into agentic pre-flight workflows, requiring deterministic, non-hallucinating validation and bounded tool surfaces (`<= 25` coherent tools with strict schemas).
- **Procurement mandates verifiable software provenance.** EU DORA (applicable since January 2025) and Cyber Resilience Act timelines make CycloneDX SBOMs, SLSA Level 3 attestations, reproducible wheels and continuous fuzzing mandatory checkboxes for financial libraries.

### Competitors

Download and star figures from GitHub and PyPI metadata recorded in `docs/COMPARISON.md` and `pain001.github.io/data/claims.yml` (verified 2026-12-08).

| Tool | Adoption | Best At | Where pain001 Stands |
| --- | --- | --- | --- |
| `python-sepaxml` (`sepaxml`) | Widely used Python SEPA package | Lightweight Python dict-to-XML SEPA credit transfer and direct debit generation | `pain001` covers 13 ISO 20022 editions (not SEPA-only), `Decimal` amounts (not integer cents), bundled XSD + Schematron + rail profiles, CLI/REST/MCP/LSP and SLSA provenance |
| `iso20022` / generic XSD codegen (`xsdata`) | General Python XML databinding | Generating Python dataclasses for arbitrary ISO 20022 XSDs | Codegen libraries emit raw schema bindings without tabular loaders, IBAN/BIC/LEI checks, control-sum computation, scheme rulebooks or SARIF diagnostics |
| Enterprise treasury engines ( commercial TMS / Java SDKs ) | Standard inside Tier-1 banks | Live EBICS/SWIFTNet connectivity, multi-bank workflow approvals and settlement | `pain001` deliberately excludes settlement and EBICS dialects, winning as an auditable, zero-network library and CI gate inside a customer's own perimeter |

**Table stakes pain001 lacks:** Inbound JSON twin deserialisation (ADR-0005 Phase D), external co-maintainer review (`Code-Review` Scorecard score), and distro-native Repology presence.

**Advantages pain001 can own:** 100% XSD element/branch coverage corpus across 13 editions, downloadable auditor evidence packs on every signed release, deterministic review-only AI agent tools (`pain001-mcp`) that refuse to guess financial identifiers, and lockstep five-language conformance SDKs.

### Research Baseline

| Work | Idea | Use in pain001 | Mark |
| --- | --- | --- | --- |
| ISO 20022 Registration Authority (2025), *ISO 20022 JSON Schema 2020-12 Generation Rules* | Deterministic XML-to-JSON twin mapping and schema derivation | Outbound twins (`v0.0.69`); inbound deserialisation planned in P1.1 | Kept |
| Zalewski / Google OSS-Fuzz & ClusterFuzzLite (2021-2026) | Coverage-guided continuous PR fuzzing with regression corpus replay | `.clusterfuzzlite/` and `cflite-pr.yml` across parsers in `v0.0.97` (P0.2) | Added |
| DeMillo, Lipton, Sayward (1978) / `mutmut` 3 | Mutation adequacy as a stronger fault-detection bar than 100% branch coverage | Sharded fast/weekly mutation gates with per-function survivor ratchet (`mutation-baseline.json`) | Modified |

## 5. Scored Audit

### Engineering Scorecard

| Category | Score | Primary Bottleneck | Key Unlock to 10 |
| --- | --- | --- | --- |
| Architecture and Features | 8/10 | JSON twins and faces are outbound-only; 54 pre-existing functions sit in `complexity-baseline.json` | Ship inbound twin deserialisation (P1.1) and burn down `complexity-baseline.json` to zero (P1.5) |
| Performance and Resources | 7/10 | Benchmarks are smoke-run in CI without pinned bare-metal latency/memory regression ceilings, and `pain001-fast` is still experimental | Record reproducible throughput/RSS baselines and graduate `pain001-fast` differential parity (P1.4) |
| Security and Supply Chain | 8/10 | Solo-maintainer governance caps OpenSSF Scorecard `Code-Review` at 0; four accepted CodeQL workflow exceptions require periodic review | Recruit a second maintainer (D1) and keep ClusterFuzzLite + dependency baseline green across all 14 repos (P0.2) |
| Verification and Reliability | 9/10 | Fast mutation tier carries ~4 percentage points of run-to-run variance (85% floor vs 100% branch coverage) and 6 companions lagged `v0.0.96` tagging | Complete lockstep `v0.0.97` publications (P0.1) and raise deterministic mutation floor to 90%+ (P1.2) |
| Product, DX and Observability | 8/10 | `pain001-mcp` had 30 tools (above Glama's 25-tool coherence ceiling) and external plugin contract lacks third-party author sign-off (#179) | Ship `<= 25` consolidated MCP tools in `v0.0.97` (P0.3) and complete external plugin validation (P1.3) |

#### Architecture and Features: 8 to 10

**Strong.** Registry-driven support for 13 ISO 20022 schemas (`pain001/xml/message_registry.py`), PEP 562 lazy package exports (`pain001/__init__.py`), four-protocol plugin substrate (`pain001/plugins/`), Schematron + CEL + 18 rail profiles (`pain001/validation/`), outbound ISO JSON twins and UK Open Banking / Berlin Group faces (`pain001/twins/`, `pain001/faces/`, ADR-0005), and BAH + trust-anchor XML-DSig verification (`pain001/security/`, ADR-0012).

**Blockers.**

- Outbound twins and faces cannot yet be parsed back into canonical payment records or XML (ADR-0005 Phase D, P1.1).
- `complexity-baseline.json` still grandfathers historical functions above the 10/15/30/60 ceilings (F7, P1.5).

**Plan blind spots.** `ROADMAP.md` did not track complexity-baseline burn-down or companion MCP tool-count coherence.

**The 10/10 bar.** (1) Lossless round-trip XML <-> ISO JSON twin deserialisation across all 13 bundled schemas; (2) `complexity-baseline.json` reduced to `{}` (zero grandfathered functions); (3) external plugin contract validated by an independent author (#179). **Gate:** `Complexity ceilings` and `Corpus coverage` required CI checks.

#### Performance and Resources: 7 to 10

**Strong.** Streaming chunk generation (`process_files_streaming`) bounds memory on large batches, PEP 562 lazy loading keeps CLI startup fast (`tests/test_code_scanning_regressions.py:101`), and `make perf` runs `tests/perf_benchmarks.py` in `quality.yml` without `|| true`.

**Blockers.**

- Benchmark runs on shared GitHub runners cannot assert tight p99 latency or peak-RSS budgets without false failures (F8).
- `pain001-fast` ships ABI3 wheels on GitHub Releases only and lacks a published differential benchmark report against pure-Python validators (D3, P1.4).

**Plan blind spots.** Earlier roadmap milestones tracked throughput guards locally (`< 500ms / 1000 tx`) without a dedicated hardware or relative-ratio CI memory gate.

**The 10/10 bar.** (1) Peak-RSS O(1) streaming memory bound asserted in CI across 10k-row synthetic batches; (2) `docs/BENCHMARKS.md` publishes reproducible relative ratios and hardware specs for pure-Python vs `pain001-fast`; (3) zero benchmark regressions across two consecutive releases. **Gate:** `Performance benchmarks` job in `quality.yml`.

#### Security and Supply Chain: 8 to 10

**Strong.** `defusedxml` inbound XML hardening, mandatory XSD validation, CWE-1236 CSV formula-injection shielding, pinned SFTP host keys, SHA-pinned GitHub Actions (`tests/test_code_scanning_regressions.py:167`), hash-locked CI requirements (`--require-hashes`), CycloneDX + SPDX SBOMs, SLSA Build Level 3 provenance (`ci.yml`), SSH-signed tags (`KEYS.asc`), downloadable auditor evidence packs, and zero open Dependabot, code-scanning or secret-scanning alerts across all 14 repositories (Verified 2026-12-11). `v0.0.97` adds `.clusterfuzzlite/` and `dependency-baseline.json` across the suite.

**Blockers.**

- Solo-maintainer repository governance yields 0/10 on OpenSSF Scorecard `Code-Review`, capping the aggregate Scorecard at ~8.4 (D1).
- Four accepted workflow/tooling exceptions in `docs/security-exceptions.json` require re-review before 2026-12-23.

**Plan blind spots.** Continuous PR fuzzing via ClusterFuzzLite and lockfile dependency-count ratchets were absent prior to `standards` v0.0.19 (F3, F4).

**The 10/10 bar.** (1) ClusterFuzzLite PR fuzzing and seed-corpus replay green on every parser repository; (2) `dependency-baseline.json` enforced in CI across all 14 repositories; (3) OpenSSF Scorecard `>= 9.0` once a second maintainer enables mandatory review. **Gate:** `Security`, `ClusterFuzzLite PR fuzzing` and `OpenSSF Scorecard` workflows.

#### Verification and Reliability: 9 to 10

**Strong.** Non-negotiable 100% line and branch coverage floor across Python 3.11-3.14, `mypy --strict`, byte-exact golden XML regression tests, 100% XSD schema element and choice-branch corpus coverage (`make corpus-coverage`), XML-DSig cross-tool interop against `signxml` and `xmlsec1`, sharded `mutmut` 3 mutation testing at an 85% floor with a per-function survivor ratchet (`mutation-baseline.json`), live five-language SDK conformance testing, and `scripts/check_ecosystem.py`.

**Blockers.**

- Six companion repositories (`pain001-mcp` and the five SDKs) were merged for `0.0.96` without completing their `v0.0.96` GitHub Releases, leaving `Suite Consistency` red on `main` (F1).
- Fast mutation score varies by ~4 points across runs (`Makefile:134`) and full-suite score sits below 85% backlog.

**Plan blind spots.** None; the publication audit caught F1 immediately as designed.

**The 10/10 bar.** (1) `make ecosystem-check` passes at 100% across all 14 repositories after every release; (2) deterministic mutation testing at `>= 90%` on both fast and full tiers with zero run-to-run flakiness. **Gate:** `Quality Gate (all)`, `Mutation Testing (Fast)` and `Suite Consistency`.

#### Product, DX and Observability: 8 to 10

**Strong.** Runnable Quick Start verified verbatim in pytest (`tests/test_documentation_accuracy.py:60`), 20+ self-checking numbered examples covering every public symbol and CLI command, structured JSON output (`--format json`, `--format sarif`), Prometheus `/metrics` and OpenTelemetry spans, interactive Scalar OpenAPI docs on `docs.pain001.com`, Pyodide browser demo on `pain001.com`, and generated manpage + shell completions (`GNUmakefile` in `v0.0.97`).

**Blockers.**

- `pain001-mcp` exposed 30 tools, exceeding Glama's 25-tool Server Coherence threshold (`MCP-SERVER-STANDARD.md` section 4, F5, fixed in `v0.0.97` via P0.3).
- External third-party plugin author feedback (#179) is still pending before declaring the plugin contract battle-tested outside the maintainer's own plugins.

**Plan blind spots.** Unix `GNUmakefile` manpage/completion installation and `cloudcdn.pro` README demo hosting were missing before `v0.0.97`.

**The 10/10 bar.** (1) `pain001-mcp` holds Grade A across all four Glama dimensions (licence, quality, security, maintenance) with `<= 25` tools; (2) `make DESTDIR=/tmp/stage install` installs CLI docs and completions cleanly on Linux and macOS; (3) at least one external contributor validates `pain001-plugin-template`. **Gate:** `Documentation build`, `Docs lint` and `Staged install` CI jobs.

### Repository Standard

Scored for `sebastienrousseau/pain001` on `feat/v0.0.97` using the `REPO-STANDARD.md` 0-10 rubric (scores resting on trust rather than a required check cap at 8).

| # | Category | Score | Evidence | Gate That Holds It |
| --- | --- | --- | --- | --- |
| C1 | Identity and README | 9 | Canonical `README-TEMPLATE.md` layout generated by `scripts/render_readme.py`, `cloudcdn.pro` logo and `demo-0.0.97.gif`, minimum-toolchain policy table, `preflight_release.py` version-pin checks, verbatim Quick Start execution test | `docs-lint.yml`, `tests/test_documentation_accuracy.py` |
| C2 | Documentation | 9 | `docs/` Sphinx manual on `docs.pain001.com` (Workers), `-W` warnings denied, 12 ADRs, `docs/MIGRATION.md`, `docs/IMPLEMENTATION-PLAN.md`, `make linkcheck`, author link on every built HTML page | `docs.yml`, `quality.yml` (`documentation`, `linkcheck`) |
| C3 | Build and Install UX | 9 | `Makefile` + `GNUmakefile` (`PREFIX`/`DESTDIR`), build-time `pain001.1` manpage and bash/zsh/fish completions generated from Click CLI definitions, CI staged-install smoke job on Linux and macOS | `ci.yml` (`install-smoke`) |
| C4 | Releases and Pre-built Binaries | 9 | Monotonic `0.0.x` SemVer, SSH-signed tags, Keep-a-Changelog, tag-triggered trusted PyPI publishing, CycloneDX + SPDX SBOMs, SLSA Level 3 provenance, auditor evidence pack, `passmcp`-style release notes | `ci.yml` (`dist`, `build`, `publish`, `provenance`, `release-notes`) |
| C5 | Packaging and Distribution | 8 | Multi-arch non-root container image on GHCR with digest-pinned bases, `pkg/` recipes (`deb`, `rpm`, `brew`, `nix`, `aur`), `docs/packaging.md`, reproducible wheel/sdist build verified twice in CI; not yet in upstream Debian/Fedora/Repology | `ci.yml` (`dist`), `docker.yml` |
| C6 | Quality Gates in CI | 9 | Python 3.11-3.14 + macOS matrix, 100% line/branch coverage, 100% docstrings, `mypy --strict`, every example executed, `make perf`, AST public-API breakage check (`make api`), ClusterFuzzLite PR fuzzing + seed corpus replay, sharded mutation gate | `ci.yml`, `quality.yml`, `cflite-pr.yml` |
| C7 | Supply Chain and Security | 8 | `SECURITY.md`, Dependabot, `pip-audit --require-hashes`, `bandit`, CodeQL, `zizmor`, `dependency-baseline.json` ratchet, SHA-pinned Actions, `KEYS.asc`; Scorecard 8.4 (below 9.0 solely due to solo-maintainer `Code-Review`) | `security.yml`, `codeql.yml`, `zizmor.yml`, `scorecard.yml` |
| C8 | Community and Governance | 8 | `CODE_OF_CONDUCT.md`, `CONTRIBUTING.md`, `GOVERNANCE.md`, `SUPPORT.md`, `CITATION.cff`, `AGENTS.md`, canonical `PR-TEMPLATE.md`, `.editorconfig`, pre-commit, `docs/ecosystem.json` CI parity, `.devcontainer` Docker build CI check; single maintainer | `docs-lint.yml`, `ci.yml` (`devcontainer`), `suite-consistency.yml` |
| | **Average** | **8.6** | (8.625 unrounded across C1-C8; family-wide Repository Standard average 8.4 across all 14 repos) | |

### Score History

| Date | Engineering | Repository | Change and Reason |
| --- | --- | --- | --- |
| 2026-12-11 | 8.0 | 8.6 | First in-repo scored audit under `IMPLEMENTATION-PLAN-TEMPLATE.md` (`standards` v0.0.19) with L3 alignment on `feat/v0.0.97` |

### Ceilings Code Cannot Lift

| Item | Today | Ceiling Now | What Lifts It |
| --- | --- | --- | --- |
| OpenSSF Scorecard `Code-Review` | 0 / 10 | 0 with one maintainer (aggregate Scorecard ~8.4) | Recruiting a second maintainer (D1) and enabling >=1 required approving review |
| Independent bank acceptance certification | Synthetic + public rulebooks | Cannot certify proprietary bank ingress rules | Licensed customer/partner testing against a target bank's MyStandards portal |
| Upstream Repology distro count | 0 distros | 0 until external distro maintainers adopt packages | Filing and maintaining Debian, Fedora, Homebrew-core or nixpkgs submissions |

## 6. Findings

| ID | Severity | Category | Finding | Evidence | Provenance | Fixed By |
| --- | --- | --- | --- | --- | --- | --- |
| F1 | High | Verification and Reliability | Six ecosystem repositories (`pain001-mcp`, `pain001-sdk-go`, `pain001-sdk-java`, `pain001-sdk-rust`, `pain001-sdk-dotnet`, `pain001-sdk-cpp`) lacked published `v0.0.96` GitHub Releases while core was at `v0.0.96`, causing `Suite Consistency` to fail on `main`. | `python3 scripts/check_ecosystem.py` output (`rc=1`, 6 members at `v0.0.95`), 2026-12-11 | Verified | P0.1 |
| F2 | High | Community and Governance | `docs/IMPLEMENTATION-PLAN.md` was missing from `pain001` despite being indexed in `standards/docs/PLANS.md:43`, and none of the 13 companion READMEs linked to it (`AGENTS.md` section 13.1). | `ls docs/*PLAN*` (no match), `audit_ecosystem.py` (`plan_link_in_readme=False` on all 14), 2026-12-11 | Verified | P0.2 |
| F3 | Medium | Security and Supply Chain | None of the 14 repositories carried `.clusterfuzzlite/` and a `cflite-pr.yml` workflow for continuous PR fuzzing (`AGENTS.md` section 6.1), nor replayed a committed seed corpus in `make check`. | `audit_ecosystem.py` (`clusterfuzzlite=False` on all 14), 2026-12-11 | Verified | P0.2 |
| F4 | Medium | Security and Supply Chain | None of the 14 repositories enforced a committed lockfile dependency-count baseline (`dependency-baseline.json`) that may only shrink (`AGENTS.md` section 11.4). | Portfolio search for `*dependency*baseline*`, 2026-12-11 | Verified | P0.2 |
| F5 | High | Product, DX and Observability | `pain001-mcp` registered 30 MCP tools, exceeding the 25-tool Server Coherence ceiling documented in `MCP-SERVER-STANDARD.md` section 4 (`Tool Count` scored 2/5 at 30 tools). | `pain001-mcp/glama.json:8` (`30 tools`), `MCP-SERVER-STANDARD.md:174`, 2026-12-11 | Read | P0.3 |
| F6 | Medium | Identity and README | All 14 READMEs loaded demo GIFs from `raw.githubusercontent.com` (or `pain001.com` WebP on the site repo), and `pain001-mockbank`, `pain001-plugin-template` and `pain001.github.io` loaded non-`cloudcdn.pro` logos, violating `standards` v0.0.19 (`AGENTS.md` section 7.1.1). | `audit_ecosystem.py` (`has_demo_cdn=False` on all 14), 2026-12-11 | Verified | P0.2 |
| F7 | Medium | Community and Governance | All 14 repositories carried a 14-line legacy `.github/pull_request_template.md` instead of the canonical `PR-TEMPLATE.md`, and 13 of 14 lacked `.compliance.yml`. | `audit_ecosystem.py` (`pr_template_exact=False` on all 14, `.compliance.yml=False` on 13), 2026-12-11 | Verified | P0.2 |
| F8 | Medium | Documentation | `pain001/docs/conf.py:17`, companion manuals and `pain001.github.io` footers omitted `<a href="https://sebastienrousseau.com/" rel="author">Sebastien Rousseau</a>` on every built HTML page (`AGENTS.md` section 7.1.2). | `pain001/docs/conf.py:17`, `pain001.github.io` grep, 2026-12-11 | Verified | P0.2 |
| F9 | Medium | Verification and Reliability | `pain001-sdk-java` `Docs` workflow failed on `main` (run `48158581281`, step `Manual and Javadoc`), and 8 Dependabot PRs were open across `pain001-lsp` (#142-#143) and `pain001-mockbank` (#74-#79). | `gh run view 48158581281`, `check_github_hygiene.py`, 2026-12-11 | Verified | P0.4 |
| F10 | Low | Architecture and Features | `pain001/complexity-baseline.json` grandfathers historical functions above the per-function complexity ceilings, and fast mutation testing varies by ~4 points between runs (`Makefile:134`). | `pain001/complexity-baseline.json`, `pain001/Makefile:134`, 2026-12-11 | Read | P1.2, P1.5 |

## 7. The Plan

Every item is marked Kept, Modified, Added or Cut against the pre-`v0.0.97` `ROADMAP.md` baseline. Each phase is shippable on its own.

### P0: Critical Fixes and Live Obligations (`v0.0.96` backfill and `v0.0.97`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P0.1 Lockstep publication completion | Modified | Next | Finish the 6 pending `v0.0.96` releases or supersede directly with coordinated `v0.0.97` releases across all 14 repositories | `make ecosystem-check` exits 0 (`pain001 0.0.97: COMPLETE (14 repositories)`) and `Suite Consistency` is green on `main` |
| P0.2 `standards` v0.0.19 and L3 rollout across all 14 repos | Added | Partial | Add `.compliance.yml` (`tier: L3`), canonical `PR-TEMPLATE.md`, `docs/IMPLEMENTATION-PLAN.md` + sibling links, `cloudcdn.pro` logos and `demo-0.0.97.gif` assets, HTML author links, `GNUmakefile` + manpages/completions, `pkg/`, `docs/MIGRATION.md`, reproducible-build checks, API breakage checks, `dependency-baseline.json`, devcontainer CI smoke checks, and ClusterFuzzLite + seed corpus replay | `audit_compliance.py` reports `target_tier: L3`, `readme_template: pass`, zero `raw.githubusercontent.com` images, and every repository's `make check` passes |
| P0.3 `pain001-mcp` 25-tool consolidation | Added | Partial | Fold rare read-only inspection tool pairs in `pain001-mcp` from 30 tools down to `<= 25` parameterised tools with `DEPRECATIONS.md`, updated `docs/tools.md` and `glama.json` | `tools/list` returns `<= 25` tools, 100% line/branch coverage holds, and Glama live card scores Grade A across all four badges |
| P0.4 Hygiene: Dependabot fold-in and `pain001-sdk-java` Docs fix | Added | Partial | Fold `pain001-mockbank` #74-#79 and `pain001-lsp` #142-#143 (`pygls` 3.0.0 compatibility) into `feat/v0.0.97`, and fix `pain001-sdk-java` `make manual` failure | `gh pr list --author app/dependabot` is empty across all 14 repos after merge, and `pain001-sdk-java` `Docs` workflow is green on `main` |

### P1: Core Architecture and Performance (`v0.0.98` to `v0.0.102`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P1.1 Inbound twin deserialisation (ADR-0005 Phase D) | Kept | Open | Parse ISO 20022 RA 2025 JSON twins (and subsequently Open Banking faces per D2) back into canonical payment models and XSD-valid XML | Round-trip XML -> JSON twin -> XML passes across all 13 bundled schemas at 100% branch coverage |
| P1.2 Deterministic 90% mutation floor | Modified | Open | Eliminate time/order sensitivity in fast-tier tests and kill surviving XML/corpus mutants to raise `MUTATION_FLOOR` from 85 to 90 | Three consecutive CI runs vary by `< 0.5%` and `make mutate-fast` passes with `MUTATION_FLOOR=90` |
| P1.3 External plugin-author validation (#179) | Kept | Open | Have an independent external contributor build and publish a plugin from `pain001-plugin-template` without modifying core | External plugin repository passes CI against `PAIN001_API_VERSION` and feedback is recorded in `docs/adr/` |
| P1.4 `pain001-fast` differential parity and streaming RSS gate | Modified | Open | Add 1M-input differential property tests + reproducible benchmark table comparing `pain001-fast` vs pure Python, and assert bounded streaming RSS in CI | `docs/BENCHMARKS.md` records reproducible ratios and `quality.yml` gates streaming peak RSS |
| P1.5 Zero-backlog `complexity-baseline.json` | Added | Open | Refactor grandfathered functions in `pain001` and `pain001.github.io` worst-first under the 10/15/30/60 ceilings | `complexity-baseline.json` contains zero grandfathered functions in `pain001` |

### P2: Differentiators Backed by Research (`v0.0.103+`)

| Item | Mark | State | Change | Done When |
| --- | --- | --- | --- | --- |
| P2.1 Offline bank-guideline differential harness | Added | Open | Provide an offline CLI/harness (`pain001 check --bank-pack <local-zip>`) that evaluates user-supplied MyStandards XSD/Schematron overlays without committing restricted bank material | Tested against synthetic bank overlay fixtures in CI with zero bank-restricted files in git |

### Item Detail

#### P0.1. Lockstep publication completion

- **Problem:** F1 (`scripts/check_ecosystem.py` reports 6 members at `v0.0.95` while 8 are at `v0.0.96`).
- **Change:** Provide `/tmp/pain001/complete-v0.0.96.sh` to approve/tag remaining `v0.0.96` publications and `/tmp/pain001/release-v0.0.97.sh` to merge and tag `v0.0.97` in two waves (core and standalone repos first, PyPI consumers of core second once `pain001 0.0.97` lands on PyPI).
- **Files:** `pyproject.toml`, `CHANGELOG.md`, `releases/v0.0.97.md` across all 14 repositories.
- **Interface:** No public Python/REST signature change; suite version moves to `0.0.97`.

```bash
python3 scripts/check_ecosystem.py --version 0.0.97
```

- **Test first:** `python3 scripts/check_ecosystem.py` (currently exits 1 with 6 incomplete repositories).
- **Done when:** `python3 scripts/check_ecosystem.py --version 0.0.97` exits 0 across all 14 repositories.
- **Gate:** `Suite Consistency` (`suite-consistency.yml`).
- **Breaking:** None for core (`pain001-mcp` tool consolidation is covered under P0.3).
- **Rollback:** Fix forward with `v0.0.98`; published tags are never rewritten.
- **Effort:** M · **Depends on:** P0.2, P0.3, P0.4 · **Owner:** Sebastien Rousseau

#### P0.2. `standards` v0.0.19 and L3 rollout across all 14 repos

- **Problem:** F2, F3, F4, F6, F7, F8 across `pain001` and its 13 companions.
- **Change:** Add `.compliance.yml` (`tier: L3`), canonical `.github/pull_request_template.md`, `docs/IMPLEMENTATION-PLAN.md`, `docs/MIGRATION.md`, `GNUmakefile` with generated manpages and completions (`scripts/gen_cli_docs.py`), `pkg/` recipes, `scripts/check_api.py`, `scripts/check_links.py`, `dependency-baseline.json` + `scripts/check_dependencies.py`, `.clusterfuzzlite/` + `cflite-pr.yml` + seed corpus replay, devcontainer Docker build smoke job, HTML author attribution links, and `cloudcdn.pro` `demo-0.0.97.gif` assets.
- **Files:** `.compliance.yml`, `GNUmakefile`, `Makefile`, `docs/IMPLEMENTATION-PLAN.md`, `docs/MIGRATION.md`, `docs/conf.py`, `docs/readme-template.md`, `docs/readme-values.json`, `dependency-baseline.json`, `.clusterfuzzlite/*`, `.github/workflows/*`, `scripts/*`.
- **Interface:** Adds `make man`, `make completions`, `make linkcheck`, `make api`, `make reproducible`, `make deps-baseline`, `make fuzz-corpus`, and `GNUmakefile` `make install` / `make uninstall`.

```bash
make check && make docs && make linkcheck && make api && make reproducible
```

- **Test first:** `audit_compliance.py` (reported 12/14 repos at `candidate_tier: L1` and `has_demo_cdn=False` on all 14).
- **Done when:** Every repository's `make check` passes, built HTML pages all contain the `rel="author"` link, and `audit_compliance.py` reports L3 compliance signals and `readme_template: pass`.
- **Gate:** `ci.yml`, `quality.yml`, `docs.yml`, `docs-lint.yml`, `cflite-pr.yml`.
- **Breaking:** None.
- **Rollback:** Revert individual workflow or Makefile additions on `feat/v0.0.98`.
- **Effort:** L · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P0.3. `pain001-mcp` 25-tool consolidation

- **Problem:** F5 (`pain001-mcp/glama.json:8` lists 30 tools; Glama `Tool Count` coherence penalises servers above 25 tools).
- **Change:** Fold closely paired read-only list/detail inspection tools into parameterised tools so total registered tools are `<= 25`, preserving every capability, output schema and annotation, and documenting replacements in `DEPRECATIONS.md` and `docs/tools.md`.
- **Files:** `pain001-mcp/pain001_mcp/`, `pain001-mcp/tests/`, `pain001-mcp/docs/tools.md`, `pain001-mcp/glama.json`, `pain001-mcp/DEPRECATIONS.md`.
- **Interface:** Consolidated `pain001-mcp` MCP tool list (`<= 25` tools).

```bash
poetry run python -c "from pain001_mcp.server import list_registered_tools; assert len(list_registered_tools()) <= 25"
```

- **Test first:** Assert `tools/list` count `<= 25` (fails at 30 on `v0.0.96`).
- **Done when:** `pain001-mcp` registers `<= 25` tools, passes 100% line/branch coverage, and `glama.json` matches.
- **Gate:** `pain001-mcp` `ci.yml` and `mcp-inspect.yml`.
- **Breaking:** Consolidates folded MCP tool names in `pain001-mcp` `0.0.97` by maintainer decision D5; recorded in `DEPRECATIONS.md` and `CHANGELOG.md`.
- **Rollback:** Re-expose legacy tool aliases if an adopter workflow blocks on them, while staying `<= 25` by splitting a separate companion if ever needed.
- **Effort:** M · **Depends on:** D5 · **Owner:** Sebastien Rousseau

#### P0.4. Hygiene: Dependabot fold-in and `pain001-sdk-java` Docs fix

- **Problem:** F9 (`pain001-sdk-java` `Docs` run `48158581281` failed on `main`; 8 open Dependabot PRs across `pain001-lsp` and `pain001-mockbank`).
- **Change:** Fix Javadoc/manual build in `pain001-sdk-java`, fold `pain001-mockbank` #74-#79 updates, and widen `pygls` compatibility to `>=2.1,<4` so `pain001-lsp` adopts `pygls` 3.0.0 (#142-#143).
- **Files:** `pain001/pyproject.toml`, `pain001-lsp/pyproject.toml`, `pain001-mockbank/pyproject.toml`, `pain001-sdk-java/Makefile` / `pom.xml`.
- **Interface:** Dependency floors and Javadoc build configuration only.

```bash
make manual && ./mvnw test
```

- **Test first:** `make manual` in `pain001-sdk-java` and `pytest` against `pygls` 3.0.0 in `pain001-lsp`.
- **Done when:** All tests and manual builds pass locally and in CI, and superseded Dependabot PRs are closed on merge.
- **Gate:** `ci.yml` and `docs.yml` in each repository.
- **Breaking:** None.
- **Rollback:** Pin previous patch floor on a new commit if an upstream regression surfaces.
- **Effort:** S · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.1. Inbound twin deserialisation (ADR-0005 Phase D)

- **Problem:** Outbound JSON twins (`pain001/twins/`) have no inverse parser back to validated XML or flat payment records.
- **Change:** Add `pain001.twins.parse_iso_json_twin` and CLI `pain001 twin import` validating inbound payloads against bundled JSON Schema 2020-12 and emitting XSD-validated XML.
- **Files:** `pain001/twins/`, `pain001/cli/`, `tests/test_twins_import.py`, `docs/twins.md`.
- **Interface:** `pain001.twins.parse_iso_json_twin(payload: str | bytes | Mapping[str, Any], message_type: str) -> str`.

```python
xml_text = parse_iso_json_twin(json_payload, message_type="pain.001.001.09")
```

- **Test first:** Round-trip every corpus XML document through `to_iso_json_twin` -> `parse_iso_json_twin` and assert XSD validity and semantic equivalence.
- **Done when:** All 13 message editions round-trip at 100% branch coverage and ClusterFuzzLite fuzzes the inbound JSON twin parser.
- **Gate:** `ci.yml` (`quality-gate`) and `cflite-pr.yml`.
- **Breaking:** None (additive API).
- **Rollback:** Revert module before release tag if round-trip ambiguities remain.
- **Effort:** L · **Depends on:** D2 · **Owner:** Sebastien Rousseau

#### P1.2. Deterministic 90% mutation floor

- **Problem:** F10 (`Makefile:134` documents ~120 mutants changing verdict across runs; floor sits at 85%).
- **Change:** Audit non-deterministic tests (wall-clock timestamps, dict/file iteration order, timeout-sensitive subprocesses), pin deterministic fixtures, and add targeted assertions for surviving mutants in `pain001.xml` and `pain001.corpus`.
- **Files:** `tests/`, `Makefile`, `mutation-baseline.json`.
- **Interface:** `MUTATION_FLOOR ?= 90` in `Makefile`.

```bash
make mutate-fast MUTATION_FLOOR=90
```

- **Test first:** `make mutate-fast MUTATION_FLOOR=90` (fails today at ~86%).
- **Done when:** `make mutate-fast` scores `>= 90.5%` across three consecutive CI runs with `< 0.5%` variance.
- **Gate:** `quality.yml` (`mutation-fast`).
- **Breaking:** None.
- **Rollback:** Keep `mutation-baseline.json` at the tightened survivor count without lowering `MUTATION_FLOOR`.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.3. External plugin-author validation (#179)

- **Problem:** All existing plugins (`pain001-loader-xlsx`, `pain001-loader-mt101`) were written by the core maintainer (`README.md:287`).
- **Change:** Support an external contributor in authoring an independent loader or scheme plugin from `pain001-plugin-template` and record contract ergonomics findings in an ADR.
- **Files:** `docs/plugins.md`, `docs/adr/`, `pain001-plugin-template/`.
- **Interface:** `pain001.plugins` (`PAIN001_API_VERSION`).

```bash
pain001 plugins list --format json
```

- **Test first:** Render `pain001-plugin-template` in a clean environment and run its generated `make check`.
- **Done when:** An independent author publishes or signs off on a working plugin and issue #179 acceptance criteria are closed in `docs/issue-audit.md`.
- **Gate:** `ci.yml` plugin contract tests.
- **Breaking:** None unless the audit motivates a versioned `PAIN001_API_VERSION` bump announced one release ahead.
- **Rollback:** Retain current `PAIN001_API_VERSION = 1`.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P1.4. `pain001-fast` differential parity and streaming RSS gate

- **Problem:** F8 (`pain001-fast` is experimental and streaming peak memory is not gated in CI).
- **Change:** Add a `tracemalloc` / `resource` peak-memory assertion test on 10,000-row streaming generation in `tests/perf_benchmarks.py` and publish a reproducible pure-Python vs `pain001-fast` differential benchmark and 1M-input property check.
- **Files:** `tests/perf_benchmarks.py`, `docs/BENCHMARKS.md`, `pain001-fast/`.
- **Interface:** Internal test and benchmark documentation; optional PyPI promotion per D3.

```bash
poetry run make perf
```

- **Test first:** Streaming memory growth test asserting bounded allocation delta between 1,000 and 10,000 rows.
- **Done when:** `make perf` enforces bounded streaming memory and `docs/BENCHMARKS.md` records dated comparative measurements.
- **Gate:** `quality.yml` (`perf`).
- **Breaking:** None.
- **Rollback:** Revert threshold adjustment if runner allocator overhead skews `resource` RSS (keep `tracemalloc` heap bound).
- **Effort:** M · **Depends on:** D3 · **Owner:** Sebastien Rousseau

#### P1.5. Zero-backlog `complexity-baseline.json`

- **Problem:** F10 (`complexity-baseline.json` still lists legacy functions exceeding the 10/15/30/60 ceilings).
- **Change:** Decompose legacy high-complexity functions into small pure helpers, ratcheting `complexity-baseline.json` down with `python scripts/check_complexity.py --update` in dedicated structural commits.
- **Files:** `pain001/`, `complexity-baseline.json`.
- **Interface:** Internal refactoring only; zero public API or XML output changes.

```bash
poetry run python scripts/check_complexity.py
```

- **Test first:** Run `scripts/check_complexity.py` with an empty `{}` baseline.
- **Done when:** `complexity-baseline.json` has zero entries (`{}` or empty offenders map) while 100% line/branch coverage and byte-exact golden files hold.
- **Gate:** `ci.yml` (`complexity`).
- **Breaking:** None.
- **Rollback:** `git revert` individual structural commit.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

#### P2.1. Offline bank-guideline differential harness

- **Problem:** Corporate adopters must validate generated XML against proprietary bank MyStandards XSD/Schematron packages that cannot be committed to open-source repositories.
- **Change:** Add a local-only overlay runner (`pain001 check --overlay <dir-or-zip>`) that loads a user's local XSD + Schematron bundle offline and emits a combined SARIF/JSON report with SHA-256 hashes of the rule pack used.
- **Files:** `pain001/check.py`, `pain001/cli/_check.py`, `tests/test_check_overlay.py`, `docs/bank-profiles.md`.
- **Interface:** `pain001 check --overlay PATH`.

```bash
pain001 check --overlay ./local-bank-guideline.zip --format sarif payments/*.xml
```

- **Test first:** Failing CLI/API test passing a synthetic multi-file XSD + Schematron ZIP archive to `pain001 check --overlay`.
- **Done when:** Synthetic overlay bundles pass at 100% branch coverage with hardened ZIP/XML extraction (zip-slip and XXE refused).
- **Gate:** `ci.yml` (`quality-gate`).
- **Breaking:** None (additive option).
- **Rollback:** Revert `--overlay` option before release if unused.
- **Effort:** M · **Depends on:** none · **Owner:** Sebastien Rousseau

### Release Map

| Release | Phase | Items | Breaking | Categories Lifted | Target |
| --- | --- | --- | --- | --- | --- |
| `0.0.97` | P0 | P0.1, P0.2, P0.3, P0.4 | `pain001-mcp` tool consolidation only (D5); core none | Security and Supply Chain, Verification and Reliability, Product/DX, C1-C8 L3 | 2026-12 (next) |
| `0.0.98` | P1 | P1.2, P1.5 | No | Verification and Reliability, Architecture and Features | 2027-01 |
| `0.0.99` | P1 | P1.1 | No | Architecture and Features | 2027-01 |
| `0.0.100` | P1 | P1.3, P1.4 | No | Performance and Resources, Product/DX | 2027-02 |
| `0.0.101` | P2 | P2.1 | No | Product, DX and Observability | 2027-03 |

**This week:** (1) Merge the `cloudcdn.pro` `demo-0.0.97.gif` PR; (2) merge Wave 1 `feat/v0.0.97` PRs (`pain001` core, `mockbank`, `plugin-template`, `fast`, `pain001.github.io`, and the 5 SDKs) and tag `v0.0.97`; (3) run Wave 2 PyPI floor bump for `loader-mt101`, `loader-xlsx`, `lsp`, and `mcp`, tag `v0.0.97`, and confirm `make ecosystem-check` is 100% green.

## 8. Risks and Trade-offs

| Risk or Trade-off | Likelihood | Impact | Mitigation | Trigger to Act |
| --- | --- | --- | --- | --- |
| Two-wave PyPI dependency ordering leaves companions temporarily out of lockstep if Wave 2 stalls | Medium | High | Handover script automates Wave 1 verification and Wave 2 lockfile/tag execution end to end; `Suite Consistency` alerts daily | `make ecosystem-check` exits non-zero 2 hours after core PyPI publish |
| `pain001-mcp` tool consolidation (`30 -> <=25`) breaks an agent prompt pinning an old read-only tool name | Medium | Medium | Document exact 1-to-1 parameterised replacements in `DEPRECATIONS.md`, `CHANGELOG.md` and `docs/tools.md` | User issue filed on `pain001-mcp` after `v0.0.97` |
| `cloudcdn.pro` cache immutability (1-year TTL) | Low | Medium | Version every demo GIF filename (`demo-0.0.97.gif`) and merge `cloudcdn.pro` before or alongside README updates | Any change to `.github/demo.tape` or README visual demo |
| Single maintainer bandwidth across 14 lockstep repositories | High | High | Keep companion releases automated via shared scripts (`render_ecosystem_workflows.py`, `suite_rollout.py`) and pursue D1 | Release cycle exceeds 1 day across the 14 repositories |

## 9. Not to Build

- **Cut** Live EBICS, AS2 or SWIFTNet transport adapters: bank-specific dialects (German H004, French T, Swiss EBICS) require live bank testbeds and bilateral certification that an open-source library without a named bank partner cannot verify honestly (`ROADMAP.md:196`).
- **Cut** LLM-driven generative repair of IBANs, BICs, amounts or currencies: hallucinated financial identifiers create direct settlement risk; only deterministic, review-only non-financial suggestions (`suggest_record_fix`, ADR-0006) are permitted.
- **Cut** Multi-framework SPA dashboard: the single-file vanilla HTML `/api/v1/ui` endpoint covers operator inspection with zero JavaScript build-chain attack surface.

**Unchanged and still out of scope:** Real payment settlement simulation, cross-batch stateful deduplication databases, fuzzy payee-name ML matching, and bundling proprietary bank usage guidelines.

## 10. Definition of Done

The plan is complete when:

- every Engineering Scorecard category and every Repository Standard category meets its 10/10 bar on the default branch;
- every bar's gate is a required status check;
- the last two releases kept every category (no waivers);
- every claim in the README and docs points to the test or benchmark that proves it;
- the ceilings in section 5 are lifted or still recorded with their reason.

## 11. Method and Evidence

- **Read:** `AGENTS.md`, `README.md`, `ROADMAP.md`, `CHANGELOG.md`, `SECURITY.md`, `SUPPORT.md`, `DEVELOPMENT.md`, `CONTRIBUTING.md`, `Makefile`, `pyproject.toml`, `docs/ecosystem.json`, `docs/conf.py`, `scripts/preflight_release.py`, `.github/workflows/*.yml`, and the manifests, workflows and READMEs of all 13 companion repositories, at `pain001` `8929c93` on 2026-12-11, plus `standards` at `fcf96cf` (`v0.0.19`) and `code-portfolio-compliance` at `b11a965` (`v0.0.6`).
- **Not done:** Live Cloudflare dashboard inspection requiring private API tokens; live Glama Admin tab inspection requiring the owner's browser session; bare-metal Linux benchmark isolation (D12-style dedicated host).

| Command | Result | Date |
| --- | --- | --- |
| `python3 /Users/seb/Code/Public/Python/code-portfolio-compliance/tools/suite_rollout.py check /Users/seb/Code/Public/Python` | `pain001`, `pain001-loader-mt101`, `pain001-loader-xlsx`, `pain001-lsp`, `pain001-mcp` all `identical` on both canonical conformance files | 2026-12-11 |
| `python3 scripts/check_ecosystem.py` | Identified exact 6 repositories awaiting `v0.0.96` GitHub Release (`pain001-mcp` and 5 SDKs) | 2026-12-11 |
| `gh api repos/sebastienrousseau/<repo>/{dependabot,code-scanning,secret-scanning}/alerts?state=open` | `0, 0, 0` across all 14 ecosystem repositories | 2026-12-11 |
| `audit_compliance.py` across all 14 repositories | Baseline 52%-76% (L1-L2) recorded prior to `feat/v0.0.97` L3 rollout; re-verified post-change | 2026-12-11 |

## 12. Family Members

| Repository | Role | Latest Release | Plan Coverage |
| --- | --- | --- | --- |
| `sebastienrousseau/pain001` | Lead repository: Python library, CLI, REST API, GitHub Action, container | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-fast` | Experimental Rust/PyO3 native validation extension | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-loader-mt101` | SWIFT MT101 to `pain.001` loader plugin | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-loader-xlsx` | Excel `.xlsx` / `.xlsm` loader plugin | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-lsp` | Language Server Protocol server and VS Code extension | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-mcp` | Model Context Protocol server for AI agents | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-mockbank` | Synthetic SFTP bank-response test service (`pain.002`) | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-plugin-template` | Cookiecutter scaffold for external plugins | `v0.0.96` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-sdk-cpp` | C++ REST API client SDK | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-sdk-dotnet` | .NET REST API client SDK | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-sdk-go` | Go REST API client SDK | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-sdk-java` | Java REST API client SDK | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001-sdk-rust` | Rust REST API client SDK | `v0.0.95` (`v0.0.97` prepared) | This plan |
| `sebastienrousseau/pain001.github.io` | `pain001.com` website and Pyodide browser playground | `v0.0.96` (`v0.0.97` prepared) | This plan |

## 13. Sources

Repository facts read on 2026-12-11 at `pain001` `8929c93` and companion `origin/main` heads with `git`, `gh`, `audit_compliance.py` and `suite_rollout.py`. Outside standards and specifications checked against repository records on the same day.

- Verified Sebastien Rousseau, *standards* (`v0.0.19`, commit `fcf96cf`), <https://github.com/sebastienrousseau/standards>
- Verified Sebastien Rousseau, *code-portfolio-compliance* (`v0.0.6`, commit `b11a965`), <https://github.com/sebastienrousseau/code-portfolio-compliance>
- Verified Google, *ClusterFuzzLite Documentation*, <https://google.github.io/clusterfuzzlite/>
- Read ISO 20022 Registration Authority, *pain.001 and pain.008 Message Definitions and XSD Schemas* (bundled under `pain001/templates/`)
- Read European Payments Council, *SEPA Credit Transfer and SEPA Direct Debit Rulebooks and Structured Address Guidance* (encoded in `pain001/schematron/` and `SCHEMES.md`)

## 14. Plan History

| Plan Version | Date | Change |
| --- | --- | --- |
| 1 | 2026-11-29 | Initial family roadmap and external Claude artifact indexed in `standards/docs/PLANS.md` |
| 2 | 2026-12-11 | Adopted canonical `IMPLEMENTATION-PLAN-TEMPLATE.md` (`# pain001 - Plan`) in-tree at `docs/IMPLEMENTATION-PLAN.md`, audited all 14 family repositories at `v0.0.96`, recorded D1-D8 and F1-F10, and mapped the `v0.0.97` L3 compliance rollout |
