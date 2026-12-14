# Rights review of the 68 archived branches

16 read-only reviewer agents (Claude Sonnet 5.5, no web, no write access), each covering one group of branch folders. They scanned every file for license and copyright notices, secrets, personal data, binaries and copied text, read the suspicious files and sampled the rest. Cost: $2.48. The HIGH findings were spot-checked by hand (`BRAND_ASSETS.md` line 3, the logo files, the CompleteTech `LICENSE`, the muse-mesh `NOTICE.md`).

**Update:** `preservation/20261024/pickyour.ai-a8e85c` is now metadata-only in both copies (see its `BRANCH.md`); its remote branch is untouched. Everything else is unchanged. These are findings for the leads' retention decision. 65 of the 68 branches had no HIGH or MEDIUM finding (findings sit in 3 branches).

## Summary

- **HIGH (1 branch, `preservation/20261024/pickyour.ai-a8e85c`):** CompleteTech LLC logos and branded example reports. The branch's own `BRAND_ASSETS.md` says they are not MIT-licensed. Suggested: remove before intake, unless CompleteTech gives written permission.
- **MEDIUM, same branch:** an Apache-2.0 muse-mesh patch (its license and NOTICE must travel with it), and a sub-package licensed MIT by "CompleteTech LLC" instead of "Pick Your AI contributors" (needs a contributor statement).
- **MEDIUM, `contrib/lmvdz/outreach-drafts`:** third-party contact addresses, one of which looks personal. The drafts also record that OpenRouter, Artificial Analysis, LocalScore and BuildCores (CC BY-NC-SA) data is **not** licensed for use; check that none of that data reached the KB.
- **MEDIUM, `t6/deployment-operations`:** long vendor-doc quotes, attributed with URLs and access dates. Suggested: trim the longest ones.
- 46 LOW notes (fine as is) are in the full reports.

## HIGH and MEDIUM findings

| severity | branch | path | finding | evidence | suggested action |
|---|---|---|---|---|---|
| MEDIUM | contrib__lmvdz__outreach-drafts | `files/docs/outreach/*.md`, `README.md`, `send-manifest.json` | Contact details for named third parties are published: a vendor contact address in each email draft and the manifest, and a TechPowerUp address that looks like a named individual's. The org's own sender address and a mail-relay IP and DKIM selector are also in the README. | a personal-looking address (TechPowerUp), plus vendor sales/contact addresses (about 15 vendors). These are mostly business or role mailboxes, each sourced from the vendor's own site or terms. | keep, but the leads should decide whether to publish vendor addresses and the individual's address. Consider redacting the personal-looking one. |
| MEDIUM | contrib__lmvdz__outreach-drafts | `files/docs/outreach/README.md`, `16-openrouter.md`, `17-artificial-analysis.md`, `20-unlicensed-benchmark-repos.md` | The drafts cite third-party terms (OpenRouter Terms §12, Artificial Analysis Data Platform Terms §5c) and say the data is not yet licensed. They also record that several benchmark repos have no license ("all rights reserved by default"), that BuildCores OpenDB is CC BY-NC-SA, and that LocalScore and OpenRouter data must not be used without permission. | "Do not use OpenRouter data until written permission arrives"; "repo has no licence file… we cannot show or reuse your numbers" | Not a copying problem in these files. Check that no data from those sources has entered the KB. The BuildCores (NC-SA) data is the biggest risk for an MIT relicense. |
| HIGH | preservation/20261024/pickyour.ai-a8e85c | `.agents/skills/ai-usage-ledger/assets/logo.png`, `assets/logo-dark.png` | CompleteTech LLC logos. The branch's own BRAND_ASSETS.md says they are not MIT-licensed and are trademarks or brand assets that need written permission to reuse. | BRAND_ASSETS.md: "CompleteTech LLC names, logos, seals, and brand assets… are not licensed under the MIT License." | remove before intake, unless the leads get written permission from CompleteTech |
| HIGH | same | `.agents/skills/ai-usage-ledger/assets/examples/example.png`, `example-document.png`, `example.pdf`, `example.docx`, `example-study.html` | Rendered sample reports with CompleteTech branding. They likely embed the logo and the CompleteTech contact line. The HTML has at least one base64 or `@font-face` match, so it may embed fonts or images. Font provenance is not recorded. BRANDING.md says "do not… redistribute fonts". | grep on the HTML found 1 base64/font match. The `example.md` and executive-summary source files carry "CompleteTech… [contributor email]". | remove before intake, or regenerate with neutral branding. Check embedded fonts and images. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/integrations/muse-mesh/mu.patch.txt` (52 KB), `LICENSE.mu.txt`, `NOTICE.md` | Apache-2.0 third-party material: a patch against muse-mesh/mu at revision e537b757…, with upstream context lines, a full Apache license copy, and "Copyright 2025 Muse Mesh". NOTICE.md says the license must be retained when redistributing. The patch is not MIT-relicensable. | NOTICE.md: "Apache License 2.0… retain its Apache license (`LICENSE.mu.txt`)" | keep with attribution added. Keep the Apache license and NOTICE alongside the patch and mark the patch Apache-2.0 in the intake. Otherwise remove it. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/LICENSE` | The sub-package is MIT with "Copyright (c) 2026 CompleteTech LLC". The repo's MIT copyright is "Pick Your AI contributors". The commit author is Timothy Wayne Gregg, and the contact email points to complete.tech. Whether CompleteTech has assigned or licensed the code to the project is not recorded. | LICENSE line 3 | check source license. Get a statement from the contributor and CompleteTech that the code can go in under the repo's MIT license, or keep the LICENSE file as is. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/` (the whole skill, plus `CLAW_HUB_PUBLISHING.md` and `.github/workflows/*`) | This looks like a standalone CompleteTech repo or skill package copied in as 100+ files, with its own LICENSE, CONTRIBUTING and CI. Its origin and authorship are not stated in BRANCH.md. | the files above | check source license |
| MEDIUM | t6__deployment-operations | files/research/T6-deployment-operations/deployment.md (e.g. D-N701, D-N702, D-N801, D-N901, D-N01, D-A37, D-N601) | The source-evidence tables carry many verbatim vendor-doc quotes (AWS, Microsoft, Ollama, NVIDIA, Anthropic). Each has a URL, but some run to a full paragraph. | D-N801 quotes sections 3.2 and 3.3 of the Mistral MNPL licence. D-N01 quotes a multi-sentence Azure FAQ passage. D-N901 quotes the Ollama context-length defaults. | Keep with attribution added. Each quote already has a URL and an access date. Consider trimming the longest quotes (D-N801, D-N01) to a clause. |
| MEDIUM | t6__deployment-operations | files/research/T6-deployment-operations/monitoring.md (e.g. M-A31, M-S22, M-O5, M-Q20, M-Q31, M-N301, M-N305, M-N404, M-N904) | Same pattern. Many quoted vendor passages, each with a URL and an access date. Some are 2 to 3 sentences. | M-Q31 quotes Anthropic's data-retention policy text. M-N301 and M-O5 quote OpenTelemetry changelog fragments. M-N308 quotes Google status-page labels. | Keep with attribution added. Most quotes are short and attributed. Spot-check the longest ones. |

## Full reports per group

### ces-2027
Branches reviewed: 2 | Files: 3 (completedottech: 1 markdown note; synchronic1: 1 markdown note and 1 test file). I did not count BRANCH.md or changes.patch. | Coverage: full. I read every file in files/ completely.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | contrib__completedottech__ces-hardware-shortlist-01a23e79 | files/research/ces-2027/hardware-shortlist.md | The note quotes short vendor press-release phrases in the candidate table. Each row cites a source ID that links to the publisher URL, and the Evidence table lists all sources. The quotes are phrases or fragments, not long passages. | Examples: "1,200 FP4 TFLOPS and 64GB of memory", "$1,999 at 1,000-unit volume", "available now". | keep |
| LOW | contrib__synchronic1__ces-hardware-evidence-map | files/research/ces-2027/hardware-shortlist.md | This is the same note with updates. It has the same short attributed vendor quotes. Its footnote paraphrase for C6 comes from an AMD release and is cited to S5, S6, S9 and S10. The note also links to repo commits and PRs (#533, #553), which are MIT project material. | Same quote style as above, plus a paraphrase of the AMD footnote. | keep |
| LOW | contrib__synchronic1__ces-hardware-evidence-map | files/tests/test_ces_hardware_shortlist.py | This is original test code. It has no license header, copied code or vendored code. It only parses the note's markdown tables. | It uses only stdlib imports (collections, pathlib, re, unittest). | keep |

Clean branches: none have a HIGH or MEDIUM finding. Both have only LOW notes, as listed above.

Notes:
- I found no images, PDFs, binaries, scraped pages or bulk copied vendor tables. I found no third-party license or copyright notices, and no "all rights reserved", NC or ND terms.
- I found no personal data, emails, phone numbers or secrets. The only URLs are public vendor, CES and GitHub links.
- The two branches carry nearly the same note, and synchronic1's is a later revision with more mapping detail. This is a duplication question, not a rights issue.
- The Evidence table is the only attribution. The product specs and prices are vendor facts and paraphrases, which are low risk. If you want more caution, keep the verbatim vendor quotes to short fragments.

### coverage
Branches reviewed: 3 | Files: 18 (6 per branch, plus BRANCH.md in each) | Coverage: sampled. I searched every file for signals and read the head of one snapshot JSON. I did not read the full bodies of RESEARCH_WORKFLOW.md or the scripts and tests.

The searches covered copyright, license, "all rights", "source:", "copied", key, token, secret, password, email, phone, base64 and BEGIN markers. I also counted URLs across all files and listed those in CONTRACT_MAPPING.md.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| (none) | | | | | |

The 18 files are text only: Python, Markdown and JSON. There are no images, PDFs, fonts or binaries.

I found no third-party license headers, copyright notices or "copied from" comments. I found no personal data or secrets.

- **Secret and token hits:** the only hits are the words "secret" and "token" in prose in RESEARCH_WORKFLOW.md (policy text). No values.
- **URLs:** the URLs I looked at were links to GitHub issues in the Pick-Your-AI repo itself. I did not read the other ~80.
- **Snapshot JSON:** repository-snapshot.json is a generated count summary of the repo's own proposals and market cells. It holds no vendor text.

Clean branches: contrib__CompleteDotTech__coverage-ledger, contrib__synchronic1__coverage-required-proposal-dirs, contrib__zwright8__research-refresh-511

Notes:
- The three branches are near-identical variants of one coverage-ledger tool (script, tests, docs, snapshot). The size differences are small: the zwright8 RESEARCH_WORKFLOW.md is about 1 KB larger, and its snapshot is about 260 bytes larger.
- The residual risk is the unread bodies of RESEARCH_WORKFLOW.md (about 27 KB) and CONTRACT_MAPPING.md (about 6 KB). Nothing flagged there, but a quick skim by a lead would settle it.

### market
Branches reviewed: 5 | Files: 33 | Coverage: sampled. I listed every file and ran pattern searches over all of them for licence and copyright terms, secrets, emails, IPs, home paths, base64, HTML and long quoted strings. I opened only the matched lines, so I didn't read the large .md files in full. The two "Omitted long matching line" hits in `mvp-analysis.md` and `differentiation.md` were not opened.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | contrib__AIalliAI__heading-anchor-check, contrib__synchronic1__followup-566-22dec6e (identical copies) | research/market/technical-feasibility.md (lines 118, 123, 127, 128) | The file cites third-party sources with mixed licences: llmfit (MIT), ModelFit data (CC BY 4.0), and the Logarithmic Spirals planner and ModelFit site prose (no open licence found). It says it links and summarizes and doesn't redistribute the data. | F10: "bundled data CC BY 4.0, attributed to ModelFit. No full dataset redistributed." F11: "No open license established ... link/summarize only, pending #41 reuse review." | keep. Confirm the F10 attribution is kept. The #41 reuse review is still open. |
| LOW | contrib__AIalliAI__heading-anchor-check, contrib__synchronic1__followup-566-22dec6e | research/T3-knowledge-retrieval/knowledge-base.md (line 184) | A "historical synthetic supplement" is "retained verbatim from signed 7c2bf709". This looks like the repo's own earlier text. | "retained verbatim from signed `7c2bf709`" | keep. Confirm that commit is from the repo and its contributors. |
| LOW | contrib__mr09-reviewed-launcher-checkpoint-68d493, fix__mr09-duplicate-json-keys | research/market/sizing-validation.md; scripts/mr09_measure.py; mr09_granite31_measure.py; research/market/measurements/*.executed.py | These cite third-party model cards (SmolLM2, Granite 3.1) and record their Apache-2.0 licence labels with pinned URLs. Weights are not included. | "Apache-2.0 label; artifact hashes in ledger, weights outside Git" | keep |
| LOW | all five | n/a | No images, PDFs, fonts, binaries or saved HTML. Every file is .md or .py. | `find` showed only .md and .py files | keep |

Clean branches: archive__reviewed-mr57-mr58-78b6

Notes:
- I found no non-MIT licence headers, copyright notices, "all rights reserved", CC-NC/ND terms, vendored libraries or "copied from" comments.
- I found no secrets, emails, IPs or home paths. "secret" appears only as the schema term `secret://` reference and in rules telling people not to put credentials in public receipts.
- Third-party material is cited by link with summaries. I saw no long unattributed quotations or bulk copied vendor tables.
- The two contrib branches share the same research files, and `fix__mr09` overlaps `contrib__mr09`. Deduplicate them at intake, since the findings above repeat across them.

### process-and-docs-1
Branches reviewed: 7 | Files: 36 | Coverage: sampled. The `contrib__lmvdz__outreach-drafts` files were read in full, as were the `README.md`, `send-manifest.json`, the OpenRouter, Artificial Analysis and unlicensed-repo drafts, `llms.txt`, and the applications workflow YAML. The `AIalliAI` validator, test and workflow doc, the three org prompts, the Apple docs, and `CONTRIBUTING.md` were only grepped. The grep covered copyright, license, secret and email patterns, blockquotes, and "copied from" or "adapted from" comments. I did not open the 18 vendor drafts (00–15, 18, 19) or `AGENTS.md`. No images, PDFs, fonts, binaries or HTML dumps appear in these branches.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| MEDIUM | contrib__lmvdz__outreach-drafts | `files/docs/outreach/*.md`, `README.md`, `send-manifest.json` | Contact details for named third parties are published: a vendor contact address in each email draft and the manifest, and a TechPowerUp address that looks like a named individual's. The org's own sender address and a mail-relay IP and DKIM selector are also in the README. | a personal-looking address (TechPowerUp), plus vendor sales/contact addresses (about 15 vendors). These are mostly business or role mailboxes, each sourced from the vendor's own site or terms. | keep, but the leads should decide whether to publish vendor addresses and the individual's address. Consider redacting the personal-looking one. |
| MEDIUM | contrib__lmvdz__outreach-drafts | `files/docs/outreach/README.md`, `16-openrouter.md`, `17-artificial-analysis.md`, `20-unlicensed-benchmark-repos.md` | The drafts cite third-party terms (OpenRouter Terms §12, Artificial Analysis Data Platform Terms §5c) and say the data is not yet licensed. They also record that several benchmark repos have no license ("all rights reserved by default"), that BuildCores OpenDB is CC BY-NC-SA, and that LocalScore and OpenRouter data must not be used without permission. | "Do not use OpenRouter data until written permission arrives"; "repo has no licence file… we cannot show or reuse your numbers" | Not a copying problem in these files. Check that no data from those sources has entered the KB. The BuildCores (NC-SA) data is the biggest risk for an MIT relicense. |
| LOW | contrib__lmvdz__outreach-drafts | `files/docs/outreach/README.md` | Internal operational detail is published: sending plan, DKIM selector, relay IP range, and a reference to members-only discussion #19. Not secrets, but internal. | SPF/DKIM verification notes | keep |
| LOW | contrib__CompleteDotTech__applications-parent-509-20261023 | `files/.github/workflows/link-applications-program-509.yml` | The workflow uses the built-in `github.token`, so no secret is committed. It has hard-coded issue and sub-issue IDs and is limited to one actor. It is operational, not a rights issue. | `GH_TOKEN: ${{ github.token }}` | keep, or drop as a one-off script |
| LOW | docs__apple-delivery-plan, docs__bradagi-early-contributor | `files/README.md`, `files/docs/APPLE_DELIVERY_PLAN.md` | These mention PCPartPicker as inspiration and link to Apple developer documentation. They only link or paraphrase, with no long quotes. The README states that design and wording must be original. | links only | keep |

Clean branches: contrib__AIalliAI__format-checks, contrib__CompleteDotTech__agent-review-policy-org-prompts, dot__551-llms-inoculation

Notes:
- The `AIalliAI` and `agent-review-policy-org-prompts` files are Python, tests and original prose. I found no third-party license headers, copyright lines, or secret-like strings.
- `docs__bradagi-early-contributor/files/README.md` (4688 bytes) is byte-identical in size to `README.md` in `preservation__20261024__pickyour.ai-a8e85c` (4688 bytes), which is outside my scope. It differs from the `apple-delivery-plan` README.
- The listing also showed branches outside my scope (market-completion, pullfrog-review, preservation). I did not review them. The preservation branch contains images and a vendored `LICENSE.mu.txt` plus `mu.patch.txt`, which another reviewer should check.
- `dot__551-llms-inoculation` also ships `AGENTS.md`. I only grepped it, and nothing came up.

### process-and-docs-2
Branches reviewed: 1 | Files: 103 added, 1 modified (the manifest counts 104). Of these, 104 non-patch files sit under `files/`. | Coverage: sampled. I listed every file and grepped the whole tree for license, copyright, secret and email signals. I read BRAND_ASSETS.md, BRANDING.md, NOTICE.md, LICENSE, the head of LICENSE.mu.txt and of mu.patch.txt, `.mcp.json` and `.codex/config.toml`. I did not read the scripts, tests or most reference docs line by line. I did not open the binaries (PNG, PDF, DOCX) visually. Embedded content in `example-study.html` was only counted by grep.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| HIGH | preservation/20261024/pickyour.ai-a8e85c | `.agents/skills/ai-usage-ledger/assets/logo.png`, `assets/logo-dark.png` | CompleteTech LLC logos. The branch's own BRAND_ASSETS.md says they are not MIT-licensed and are trademarks or brand assets that need written permission to reuse. | BRAND_ASSETS.md: "CompleteTech LLC names, logos, seals, and brand assets… are not licensed under the MIT License." | remove before intake, unless the leads get written permission from CompleteTech |
| HIGH | same | `.agents/skills/ai-usage-ledger/assets/examples/example.png`, `example-document.png`, `example.pdf`, `example.docx`, `example-study.html` | Rendered sample reports with CompleteTech branding. They likely embed the logo and the CompleteTech contact line. The HTML has at least one base64 or `@font-face` match, so it may embed fonts or images. Font provenance is not recorded. BRANDING.md says "do not… redistribute fonts". | grep on the HTML found 1 base64/font match. The `example.md` and executive-summary source files carry "CompleteTech… [contributor email]". | remove before intake, or regenerate with neutral branding. Check embedded fonts and images. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/integrations/muse-mesh/mu.patch.txt` (52 KB), `LICENSE.mu.txt`, `NOTICE.md` | Apache-2.0 third-party material: a patch against muse-mesh/mu at revision e537b757…, with upstream context lines, a full Apache license copy, and "Copyright 2025 Muse Mesh". NOTICE.md says the license must be retained when redistributing. The patch is not MIT-relicensable. | NOTICE.md: "Apache License 2.0… retain its Apache license (`LICENSE.mu.txt`)" | keep with attribution added. Keep the Apache license and NOTICE alongside the patch and mark the patch Apache-2.0 in the intake. Otherwise remove it. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/LICENSE` | The sub-package is MIT with "Copyright (c) 2026 CompleteTech LLC". The repo's MIT copyright is "Pick Your AI contributors". The commit author is Timothy Wayne Gregg, and the contact email points to complete.tech. Whether CompleteTech has assigned or licensed the code to the project is not recorded. | LICENSE line 3 | check source license. Get a statement from the contributor and CompleteTech that the code can go in under the repo's MIT license, or keep the LICENSE file as is. |
| MEDIUM | same | `.agents/skills/ai-usage-ledger/` (the whole skill, plus `CLAW_HUB_PUBLISHING.md` and `.github/workflows/*`) | This looks like a standalone CompleteTech repo or skill package copied in as 100+ files, with its own LICENSE, CONTRIBUTING and CI. Its origin and authorship are not stated in BRANCH.md. | the files above | check source license |
| LOW | same | `.agents/skills/ai-usage-ledger/examples/config.example.json`, `examples/report_config.completetech.json`, `scripts/render_pdf.py`, `assets/examples/example-executive-summary.md` | A named person's work email ([contributor email]) is hard-coded as the default contact line. It is the contributor's own business contact, not a secret. | `"contact": "complete.tech · [contributor email]"` | keep, or replace with a placeholder if the contributor prefers |
| LOW | same | `.agents/skills/ai-usage-ledger/references/*`, `scripts/build_report.py`, `scripts/build_dashboard.py`, `tests/test_pricing.py` | These refer to a `pricing.json` of vendor list prices, which is factual data. I did not locate or inspect the file. The `pricing.json` file is not in this branch. | build_report.py: "multiply class A tokens by published list prices in `pricing.json`" | keep. Check whether any copied vendor pricing text exists if a pricing file is added later. |
| LOW | same | `.mcp.json`, `.codex/config.toml` | These only reference public Cloudflare and GoDaddy MCP endpoint URLs. No credentials. | `https://mcp.cloudflare.com/mcp`, `https://api.godaddy.com/v1/domains/mcp` | keep |

No secrets, API keys, private keys or tokens turned up. The only key-like match is `synthetic-not-a-provider-key` in a test. All other emails are placeholders (`example@example.com`, `*.example`, `user@server.example`).

Clean branches: none

Notes:
- The branch is mostly one MIT-licensed third-party package (CompleteTech LLC) plus `README.md` and `prompts/ORGANIZATION_REDESIGN.md`. I did not review those two files in detail.
- If the leads keep the skill, the cleanest cut is to drop the logos and rendered examples (the PNG, PDF, DOCX and HTML), keep the code under MIT, and keep the Apache patch with its license and NOTICE.
- Even the MIT code needs a note that its copyright holder differs from the repo's.

### process-and-docs-3
Branches reviewed: 3 | Files: 6 (plus 3 BRANCH.md, which I didn't review) | Coverage: sampled. I diffed the two market-completion branches, and their files are byte-identical, so I reviewed one copy. I grepped all files for license, copyright, secret, token, email, phone and base64 signals and read the hits. I didn't read the 53 KB test file or the validator script line by line.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | pullfrog-review | files/.github/workflows/pullfrog-review.yml, pullfrog-issue-review.yml | The workflows use the third-party GitHub Action `pullfrog/pullfrog`, pinned by SHA. It is referenced, not vendored, and its license isn't recorded in the branch. | `uses: pullfrog/pullfrog@5925b5b6…`; `actions/checkout@d23441a4…` | keep (optionally check the pullfrog license) |
| LOW | pullfrog-review | files/.github/workflows/*.yml | The workflows reference a secret by name only. No secret value is present. | `secrets.CORALBRICKS_API_KEY` | keep |
| LOW | proposal__market-completion-current-main-c986 and proposal__market-completion-union-c986 | files/tests/test_market_validation.py | The test fixtures contain dummy credentials in URLs, which are synthetic and used to test URL rejection. | `https://user:password@example.com/...` | keep |

None of these is a rights problem. The files contain no third-party copyright or license text, no images or binaries, no scraped pages, no copied code, and no personal data.

Clean branches: proposal__market-completion-current-main-c986, proposal__market-completion-union-c986, pullfrog-review

Notes:
- The two market-completion branches are identical in files/. Only BRANCH.md and probably changes.patch differ. Treat them as one decision.
- RESEARCH_WORKFLOW.md is original process documentation with internal links. It contains no long third-party quotes.
- The pullfrog-review branch is CI configuration and AGENTS.md. The workflows run an external service (Coralbricks gateway and pullfrog), which is an operational choice and not a licensing one.

### T0-configuration-1
Branches reviewed: 10 | Files: 35 | Coverage: sampled. I grepped every file in the 10 branches for license, copyright, secret, email, token, HTML and scrape signals, blockquotes and long quoted strings. I read the header and copied-code comments of one prototype in full. I did not read the large `component-schema-compatibility.md` variants (118–326 KB each) line by line. The scope has no images, PDFs, fonts or binaries; the files are all `.md`, `.py`, `.json` and `.yaml`.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | contrib__completedottech__catalog-storage-adoption-19 | files/tests/t0_successor_integration_prototype.py (lines 9, 42–52) | Small regex and namespace-map block copied from a sibling Pick-Your-AI repo (schema PR #3, `identity/pya_identity.py`, commit cba29ba). It is in the same org, so it is probably the same rights holder, but the license of that file is not recorded. | Comment: "Copied from schema PR #3 (cba29ba) identity/pya_identity.py; unadopted." | check source license (confirm the schema repo is MIT or same-owner), then keep |
| LOW | contrib__synchronic1__pr538-isolate-pricebook-projection | files/tests/t0_successor_integration_prototype.py (lines 9, 42–52) | Same copied block as the row above. | Same comment | check source license, then keep |

All other signals were false positives:
- "license" and "licence" matches are research prose and field names, or SPDX and `LicenseRef-pya-*` identifiers used in fixtures.
- The fixture value `LicenseRef-pya-openai-services-agreement` is an identifier string, not copied terms.
- I found no copyright notices, "all rights reserved", CC-NC/ND terms or non-MIT license headers.
- I found no emails, API keys, tokens or phone numbers in these branches. The 1–8 per-file hits on my broad phone/email pattern were numeric strings and timestamps.
- I found no blockquotes or long quoted passages. Prose is original, with citations to URLs or repo paths.

Clean branches: archive__cd13-enabled-roles-44a55, codex__cd7-envelope-timestamp-checks, contrib__completedottech__planner-catalog-api-01a23e79, contrib__synchronic1__planner-cursor-roundtrip, docs__research40-acceptance-44a55, docs__t0-receipt-attribution-3521827b-20261019, dot__509-coverage-audit, fix__cd3-evidence-label-0416211, plus contrib__completedottech__catalog-storage-adoption-19 and contrib__synchronic1__pr538-isolate-pricebook-projection apart from the LOW note above.

Notes:
- My first grep ran over the whole T0-configuration directory, so it also hit out-of-scope branches (`fix__saved-*`, `research__catalog-source-policy-41-44a55`). I did not review those and made no findings on them.
- The `component-schema-compatibility.md` files are 118–326 KB. The later versions appear to be cumulative revisions of the same document. A quick full-text check of just the largest one (`catalog-storage-adoption-19`) is cheap if you want more certainty.
- I did not open `catalog-api/openapi.yaml`, `README.md` or the cd3 fixture JSON files. Grep found no license, secret or email signals in them.

### T0-configuration-2
Branches reviewed: 3 | Files: 3 (one markdown file per branch, plus BRANCH.md) | Coverage: sampled. I ran pattern searches over all three files and did not read them in full. I searched for copyright and license notices, "all rights reserved", base64 and PEM blocks, key/token patterns, email addresses, HTML, "copied from", long blockquotes and long quoted strings. For the catalog file I also checked the URL count and the scraping and terms-of-service mentions.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| none | – | – | No findings in the files/ content. | – | keep |

Clean branches: fix__saved-build-owner-constraints-3979, fix__saved-fork-warning-a94, research__catalog-source-policy-41-44a55

Notes:
- All three files are original research prose and tables. There are no images, binaries, HTML dumps, vendored code, third-party license headers, or personal data or secrets.
- `catalog-data-sources.md` has about 20 URLs, all used as citations or references. Its mentions of "terms of service" and "pricing pages" describe a sourcing policy and are not copied vendor text. There are no long blockquotes.
- The two `saved-shared-builds.md` copies (about 100 KB and 57 KB) are different revisions of one document. Their "license"/"licence" and "verbatim copy" hits are the document's own domain vocabulary, not rights notices.
- My first grep ran over the whole T0-configuration folder by mistake. That showed a sibling branch, `contrib__completedottech__catalog-storage-adoption-19`. I did not review it, because it is outside my scope.

### T1-model-selection
Branches reviewed: 4 | Files: 22 | Coverage: full file listing and regex scan of all files. I read the heads of `model-research-sources.md`, `rows.jsonl` and `model-research-inventory.json`. I didn't read the three crosswalk branches' scripts or tests, or the prose of the other codex `.md` notes, line by line.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | codex__t1-model-family-coverage | research/T1-model-selection/model-research-sources.md, model-research-sources.json | These files list vendor and Hugging Face URLs (about 70 source IDs, P01 and up) with publisher names and commit-pinned links. They are references only, with no copied page text. | The register is a table of links with observation-group labels. | keep |
| LOW | codex__t1-model-family-coverage | research/T1-model-selection/specialized-models.md, model-research-inventory.json, and the other family notes | These notes paraphrase third-party license terms for models such as SAM License, FAIR Chemistry License and TabPFN, and the inventory holds per-model facts. This is factual summary in the authors' own words. The scan found no long verbatim quotes. | Typical field: `"license_evidence": "Custom SAM License"`. | keep |
| LOW | all 3 crosswalk branches (CompleteDotTech, synchronic1, zwright8) | research/T1-model-selection/identity-crosswalk/rows.jsonl | The file is the same size, 130,895 bytes, in all three branches and seems to be identical. It is generated bookkeeping (hashes, candidate names, note references). Three contributors submitting the same file raises an authorship and duplication question. It is not a copyright problem. | Row fields: `row_sha256`, `candidate`, `source_ids`, `note_refs`. | keep, but dedupe at intake and decide whose attribution applies |

The scan found no images, PDFs, fonts, binaries, HTML dumps, vendored code, non-MIT license headers, copyright or "all rights reserved" notices, or personal data or secrets. I did not byte-compare the three crosswalk copies, and the contributors' scripts and tests looked like original code.

Clean branches: none strictly. All four have only LOW notes. In practice, contrib__CompleteDotTech__t1-identity-crosswalk, contrib__synchronic1__t1-crosswalk-supplements, contrib__zwright8__research-refresh-526 and codex__t1-model-family-coverage can be kept.

Notes:
- The regex scan for emails, tokens, keys, BEGIN blocks, base64 and copyright found no matches in any `files/` content.
- The word "license" appears many times (265 in the inventory JSON). Those are data fields describing the models' licenses, not license notices attached to the files themselves.
- The codex notes cite vendor docs and the Gemini and Cohere terms pages by link only. I saw no copied terms text.
- The crosswalk branches look like near-duplicates, differing in the README, script and test sizes. Check which one carries the intended version.

### T2-infrastructure
Branches reviewed: 7 | Files: 27 | Coverage: sampled. I ran regex scans over all 27 files for license text, copyright notices, secrets, emails, phone numbers, base64 and long quotes. I opened only the contributor-evidence JSON files, the license lines in `gpu-compute.md` and `inference-engine.md`, and the head of one catalog proposal and one measurement JSON. I did not read the large Markdown files (`gpu-compute.md`, `inference-engine.md`) or the Python test files in full.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | contrib__CompleteDotTech__sff-unit-limits-f6556 | files/evidence/power-raw-capture-A.json, power-raw-capture-IDLE.json | These are pointer and metadata files for third-party contributor captures hosted on GitHub. They are not copies of the captures. Rights are stated as CC0 with a commit-pinned LICENSE URL and a SHA-256. | `"rights": "CC0 1.0 Universal ... contributor"` | keep |
| LOW | contrib__CompleteDotTech__sff-unit-limits-f6556, contrib__CompleteDotTech__sff-external-artifacts-f6556 | files/research/T2-infrastructure/measurements/rtx-pro-4000-blackwell-sff-power-2026-10-19.json | These files hold measurement summaries from a contributor's nvidia-smi captures. Each has one short vendor datasheet quote with a link. GPU UUIDs are redacted, but PCI addresses are retained. | `"quote": "Power Consumption Total board power: 70 W"`. Redaction is stated as `UUIDs are redacted`. | keep |
| LOW | contrib__CompleteDotTech__sff-unit-limits-f6556 | files/tests/fixtures/synthetic-sff-power/*.csv, synthetic-record.json | These are synthetic test fixtures, so there is no third-party data. | The file names and the `uuid` column header mark them as synthetic. | keep |
| LOW | contrib__AIalliAI__amd-rdna4-accelerators, contrib__synchronic1__pin-amd-rocm-evidence | files/research/T2-infrastructure/gpu-compute.md (rows C03 and C19) | The file cites an AMD datasheet and AMD's terms of use. It says AMD's reuse permission for product-catalog use is unclear and that no PDF was redistributed. It is a citation table, not copied vendor text. | `no PDF copy stored`; `reuse permission unclear for product catalog, #41 follow-up` | keep |
| LOW | contrib__AIalliAI__amd-rdna4-accelerators, contrib__synchronic1__pin-amd-rocm-evidence | files/catalog/proposals/t2-compute-amd-radeon-*.json | These catalog proposals hold vendor spec facts such as VRAM, rated power and precisions, each with a source URI and a `checked_at` date. Facts are not copyrightable, and the descriptions are paraphrased. | `source_uri` points to amd.com product pages | keep |
| LOW | checkpoint__engine-research-completion-4afbf | files/research/T2-infrastructure/inference-engine.md | The file cites licenses for vLLM, llama.cpp and TGI by link and SPDX id. It states that engine licenses do not cover model or dependency terms. No license text is pasted in. | `Apache-2.0 engine source`, `MIT engine source` | keep |

Clean branches: contrib__AIalliAI__t2-rules-v1, contrib__synchronic1__t2-hosting-fixture-563

Notes:
- The scan found no secrets, API keys, private emails, phone numbers, images, PDFs, fonts, binaries, HTML dumps, vendored code or non-MIT license headers. The only `@name` strings were GitHub handles in `inference-engine.md`, and I did not inspect those.
- No long verbatim quotes turned up. The scans for blockquotes, quoted strings over 200 characters and JSON `quote`/`excerpt` fields over 120 characters found none. `gpu-compute.md` line 97 and `inference-engine.md` line 107 were too long for the grep output to show. I did not open them.
- The `gpu-compute.md` file is identical in size (83136 bytes) in the AIalliAI and synchronic1 branches. The two `amd-rdna4-accelerators.md` files differ slightly. The two `t2-rules-v1` and `t2-hosting-fixture-563` rule files overlap heavily, so these look like a dedup candidate and not a rights issue.
- The measurements are contributor-reported and marked `unverified_contributor_report`. That affects trust, not licensing. The CC0 grant rests on the contributor's own GitHub repo, so the leads may want to confirm that contributor is the same person as the PR author.

### T4-agents-integrations
Branches reviewed: 4 | Files: 46 | Coverage: sampled. I ran regex scans over every file under files/ for copyright and license text, "all rights reserved", CC-BY/non-commercial terms, keys, tokens, private keys, emails, HTML and base64 images, and long quoted strings. I opened 2 files by hand: `t4b-anthropic-web-search.json` and the first 50 lines of `tools-apis.md`. I did not read the other catalog JSON files or the research .md files in full.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | preservation__…validation-main-ef7040 | files/catalog/proposals/t4c-playwright.json (lines 10, 40) | Short quotes from the vendor README, with the source URI in provenance. | Quotes like "Playwright MCP is not a security boundary" | keep |
| LOW | preservation__…validation-main-ef7040 | files/research/T4-agents-integrations/mcp-servers.md (lines 296–297, 394, 511–512, 633, 714) | Quoted strings of 1–2 sentences. They look like project-authored rule or remediation text, not vendor copy. | None looks verbatim from a vendor | keep |
| LOW | preservation__…validation-main-ef7040 | files/catalog/proposals/t4c-github-local.json (line 43); t4c-playwright.json (line 28) | Third-party license names (MIT, Copyright 2025 GitHub; Apache-2.0) appear as factual metadata about the upstream project. No third-party license text is copied. | `"LICENSE is the MIT License (Copyright (c) 2025 GitHub)"` | keep |
| LOW | preservation__…validation-main-ef7040 | files/pricing/proposals/t4b-anthropic-web-search.json (line 27); catalog/proposals/t4b-anthropic-web-search.json (line 35) | Vendor price points ($10 per 1,000 searches) and one short quoted phrase, with source URI and date. These are facts, not a copied pricing page. | `"All prices are in USD"` | keep |

Clean branches: contrib__completedottech__correct-strands-evidence-52, contrib__synchronic1__pinned-strands-session-evidence, preservation__20261024__pickyour-ai-pr-repairs-20261016-221505-t4-pr69-73-validation-summary-50f2b0

Notes:
- I found no images, PDFs, fonts, binaries, HTML dumps, vendored code, non-MIT license headers, "all rights reserved" notices, or NC/ND terms in any branch.
- I found no secrets or personal data. The only token and API-key hits are descriptive text (for example "api_key" auth methods and "credential_ref" guidance).
- Every catalog entry records `provenance` with a source URI, a checked date and notes written in the contributors' own words. The research notes are original writing with links.
- The summary branch holds only README.md, which links to the itisSomeone fork by commit. That is a link, not copied content.
- `contrib__completedottech` and `contrib__synchronic1` each hold 2 files (the strands catalog JSON and agent-framework.md). I scanned both and read neither in full.

### T5-training-fine-tuning
Branches reviewed: 4 | Files: 62 (excluding BRANCH.md and changes.patch) | Coverage: full for file inventory and pattern scans. Sampled for content: one catalog JSON opened in full, since the 30 or so proposal JSONs share one schema, and the long quoted strings in `evaluation.md` and `fine-tuned-model.md`. The large markdown files (about 120 KB, 71 KB, 62 KB and 248 KB) were not read end to end.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | fix__dataset-artifact-handoff-95d1d | files/research/T6-deployment-operations/evaluation.md (about lines 241-700) | The file holds many verbatim vendor and paper quotes inside an evidence ledger. They are mostly one or two sentences with source IDs, but a few are longer, for example Bedrock job requirements, OpenAI and Anthropic SWE-bench scaffold descriptions, an Anthropic usage-policy clause, and a GAIA card clause. Each should carry an attributed link. | Quoted strings such as "We use an internal tool scaffold that provides access to bash commands…", "GenAI-Perf is being phased out…", and the WildGuard abstract lines at line 493 | keep with attribution added. Check that every quote has a source URL. |
| LOW | contrib__completedottech__missing-catalog-kinds-51; contrib__synchronic1__t5-unassessed-dataset-evidence | files/catalog/proposals/*.json (about 31 files per branch) | Each record has a `provenance[]` block with `source_uri`, `checked_at`, `verification_status: unverified`, and short quoted snippets in `notes`. The snippets are one sentence each. The descriptions are paraphrased facts about vendor products, such as Azure AI Search, Bedrock, MLPerf, and Llama Guard. | The Azure AI Search record quotes one sentence: "Semantic chunking is generally available in Search REST API 2026-10-01." | keep |
| LOW | contrib__completedottech__missing-catalog-kinds-51; contrib__synchronic1__t5-unassessed-dataset-evidence | files/catalog/proposals/t3-data-source-msmarco-passage-collection.json, t3-knowledge-base-msmarco-passage-v1.json, t5-training-dataset-oasst1.json, t5-training-dataset-ultrachat-200k.json | These are metadata-only pointers to third-party datasets, with no data bundled. MS MARCO is recorded as "intended for non-commercial research purposes only". The record flags the licence limits correctly. | Quote "intended for non-commercial research purposes only" | keep. Make sure the catalog never presents these as MIT-licensed content. |
| LOW | all 4 | files/research/**/*.md | The research notes also name restrictive dataset licences in `evaluation.md`: SAMSum cc-by-nc-nd, AlpacaEval CC BY-NC, and GAIA's no-republish clause. These are descriptions and not copied data. | The notes say "SAMSum's mirror card lists cc-by-nc-nd-4.0" | keep |

Clean branches: fix__t2-s3-handoff-state. The pattern scans on its files (training-compute.md, README.md and acceptance-matrix.md) found nothing, but its files were sampled by scan only. I did not read them in full.

Notes:
- The scans found no emails, phone numbers, API keys, tokens, private keys, base64 blobs, data URIs or HTML dumps in any branch.
- I found no images, PDFs, fonts or binaries. Every file is .md, .json or .py, and `tests/test_t5_dataset_governance.py` is a small original test.
- I found no non-MIT code headers, vendored code, or third-party copyright or "all rights reserved" notices. The only "license" hits were the BRANCH.md lines and discussions of dataset licences.
- The completedottech and synchronic1 branches overlap heavily. About 30 catalog JSONs are nearly identical, and both have `training-compute.md` (same size), `knowledge-base.md` (same size), the receipt file, and `fine-tuned-model.md` (120,542 vs 119,826 bytes). If both are taken, check authorship and de-duplicate.
- I could not run awk to print the long lines in `evaluation.md` (not approved), so I judged those quotes from Grep matches only.

### T6-deployment-operations-1
Branches reviewed: 9 | Files: 13 | Coverage: sampled. I grepped every file for licence, copyright, secret, email, phone, base64 and HTML signals. I also grepped for long block quotes and long quoted strings, and read the matching lines in the cost-normalisation and followup-reconciliation branches. I did not read the files line by line. The `changes.patch`, `BRANCH.md` and the sibling folders `t6__deployment-operations` and `test__t6-calculator-regressions` were out of scope and not reviewed.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | snapshot__monitoring-qualified-units-c41a802e-20261019 (same in snapshot__monitoring-offering-scope-7e9bab-20261018 at line 784, research__t6-followup-reconciliation at line 759) | research/T6-deployment-operations/monitoring.md:794 | An email-like string appears in a source-ledger quote. It is a vendor docs example address (Helicone header docs) and does not look like a private person's. | Row M-L2 quotes the Helicone docs: "…@gmail.com or <uuid> are both valid." | keep (optionally redact the address) |
| LOW | snapshot__monitoring-qualified-units-c41a802e-20261019 (same in snapshot__monitoring-offering-scope-7e9bab-20261018 at line 796, research__t6-followup-reconciliation at line 771) | research/T6-deployment-operations/monitoring.md:806 | The text `sk-sensitive-log-data` matches a key-like pattern, but it is a metric or label name and not a secret. | Appears in the source ledger as a name. | keep |
| LOW | research__t6-followup-reconciliation | research/T6-deployment-operations/evaluation.md:258 (row E-R21b) | The file quotes dataset licence terms (CC BY-NC 4.0, GAIA no-reshare). These are short attributed quotes used to flag licensing risk, and no datasets are included. | Quotes such as "released under the CC BY-NC 4.0 License" and GAIA's "not reshare" clause. | keep |
| LOW | feat__t6-guardrails; fix__guardrail-received-boundaries-d42b; research__t6-followup-reconciliation | research/T6-deployment-operations/guardrails.md (for example lines 63–65, 196) | The file cites third-party licences (Llama 4 Community License, Apache-2.0) as facts about other projects. It copies no licensed text or code. | "Llama 4 Community License, effective 2025-04-05" | keep |
| LOW | feat__t6-cost-normalisation | research/T6-deployment-operations/cost-estimate.md:73–74 | Dense rows quote vendor statements, such as AWS's "GB = 1024^3 bytes", with source tags. They are short attributed fragments and not verbatim blocks. | N5/N3/N4 source references | keep |

Clean branches: feat__t6-deployment, feat__t6-evaluation, feat__t6-monitoring

Notes:
- I found no images, PDFs, fonts, binaries, HTML dumps, vendored code, non-MIT licence headers, "all rights reserved" notices, API keys or tokens. All files in scope are `.md`.
- The large files (monitoring.md at about 280–318 KB, guardrails.md and evaluation.md at about 100–240 KB) are structured as source ledgers. Each row has an ID, URL, access date and a short quote. I saw no long unattributed verbatim passages, but I only sampled them.
- There is some risk in the files I did not read line by line. I could not rule out a few longer vendor-doc quotes in the monitoring, guardrails and evaluation ledgers. A targeted check of the longest quote cells is cheap if the leads want more certainty.
- The snapshot branches and the followup-reconciliation branch repeat the same monitoring, guardrails and evaluation content as the feat branches, with revisions. A finding in one is likely a finding in all.

### T6-deployment-operations-2
Branches reviewed: 1 | Files: 9 (8 content files plus BRANCH.md) | Coverage: sampled. Grep signal scans covered all files. I opened the quoted-evidence table rows in deployment.md and monitoring.md. I did not read the rest line by line. Some long lines hit the grep limit, so I read only a few of them. The JSON catalog and the Python files were checked by signal scan only.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| MEDIUM | t6__deployment-operations | files/research/T6-deployment-operations/deployment.md (e.g. D-N701, D-N702, D-N801, D-N901, D-N01, D-A37, D-N601) | The source-evidence tables carry many verbatim vendor-doc quotes (AWS, Microsoft, Ollama, NVIDIA, Anthropic). Each has a URL, but some run to a full paragraph. | D-N801 quotes sections 3.2 and 3.3 of the Mistral MNPL licence. D-N01 quotes a multi-sentence Azure FAQ passage. D-N901 quotes the Ollama context-length defaults. | Keep with attribution added. Each quote already has a URL and an access date. Consider trimming the longest quotes (D-N801, D-N01) to a clause. |
| MEDIUM | t6__deployment-operations | files/research/T6-deployment-operations/monitoring.md (e.g. M-A31, M-S22, M-O5, M-Q20, M-Q31, M-N301, M-N305, M-N404, M-N904) | Same pattern. Many quoted vendor passages, each with a URL and an access date. Some are 2 to 3 sentences. | M-Q31 quotes Anthropic's data-retention policy text. M-N301 and M-O5 quote OpenTelemetry changelog fragments. M-N308 quotes Google status-page labels. | Keep with attribution added. Most quotes are short and attributed. Spot-check the longest ones. |
| LOW | t6__deployment-operations | files/research/T6-deployment-operations/guardrails.md, evaluation.md | Long table lines that the grep skipped as "long matching line". They are probably the same evidence-quote tables. I did not read them in full. | Lines 33–34, 51, 65, 69, 122–130, 146, 160 and 213 in guardrails.md. Lines 241–279 in evaluation.md. | Keep. Sample them if the leads want certainty. |
| LOW | t6__deployment-operations | files/research/T6-deployment-operations/guardrails.md:75-82 | The guardrail-framework table records third-party licences (Llama 4 Community License, NVIDIA Open Model License). This is only descriptive metadata. No third-party text or code was copied. | Table column "license" | Keep. |
| LOW | t6__deployment-operations | files/research/T6-deployment-operations/guardrails.md:248-249; README.md | Public GitHub handles of contributors appear in the text. They are already in the repo's public history. | @PUSHINGSQUARES, @appletechie | Keep. |
| LOW | t6__deployment-operations | files/research/T6-deployment-operations/cost-estimate.scenarios.json | Vendor price figures and model names appear as scenario inputs. They are individual facts, not a copied price table. I did not read the whole file. | Titles such as "Gemini 3.1 Pro Preview, paid tier" | Keep. Confirm that each price has a source and a date in cost-estimate.md. |

Clean branches: none. This one has MEDIUM findings, but nothing that has to be removed.

Notes:
- I found no images, PDFs, binaries, HTML dumps, vendored code, non-MIT licence headers, "all rights reserved" notices, secrets or personal data. The `secret`, `token` and `key` hits are all about concepts, not credential values.
- The only rights question is the volume of verbatim vendor-doc quotes in the evidence tables. They are consistently attributed with a URL and an access date, so this is fair-use-style citation. The longest quotes are in deployment.md D-N801 (Mistral licence terms) and D-N01.
- The two .py files (cost-scenarios.py and test_t6_cost_scenarios.py) look like original calculator code. I found no copied-from comments or third-party headers.

### T6-deployment-operations-3
Branches reviewed: 1 | Files: 2 (plus BRANCH.md) | Coverage: full (both files read in full)

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| — | — | — | No findings | — | — |

Clean branches: test__t6-calculator-regressions

Notes:
- `cost-scenarios.py` is an original arithmetic calculator. It has no license headers, "copied from" comments, vendored code, or third-party text. It imports only the standard library.
- `test_cost_scenarios.py` uses synthetic fixtures, and its docstring says they are not price or benchmark evidence. It contains no vendor data, personal data, secrets, images, or binaries.
- The test reads `cost-estimate.scenarios.json` from the same folder, but that file is not in this branch's `files/`. It exists elsewhere in the repo, so check that file in whichever branch holds it. It may carry vendor pricing data (the test refers to a "W1-gemini" scenario and 273 quoted figures).
- BRANCH.md names the commit author and PR author as GitHub handles and a name. That is ordinary attribution metadata, not personal data in the files.

### tooling
Branches reviewed: 4 | Files: 6 | Coverage: full for 5 files by pattern scan (copyright, license, URLs, keys, emails, base64). Sampled for `test_mr09_native_capture.py`: pattern scan on the whole file, but only the first 60 of its roughly 27 KB read.

| severity | branch | path | finding | evidence (short, no secrets) | suggested action |
|---|---|---|---|---|---|
| LOW | contrib__AIalliAI__proposal-source-check and contrib__synchronic1__source-check-recursive-proposals | scripts/check_proposal_sources.py | The two branches carry a near-identical script. The only difference is `glob` vs `rglob` (line 82), so one is derived from the other. This is a duplicate-intake and authorship question, not a rights problem. | Both scripts are about 10.8 KB. The diff is one line. Neither has a license header. | keep (the leads should pick one and confirm the authors are aware of each other) |
| LOW | contrib__CompleteDotTech__mr09-canonical-tempdir-3979 | tests/test_mr09_native_capture.py | The test depends on files that are not in this branch: `scripts/mr09_native_capture.py` and a qualification-record directory (`init-r1.json`, `qualification-summary.json`). Those records may hold captured native-tool output. Their provenance and rights can't be judged from this branch. | The test reads `DIRECTORY/"init-r1.json"` and `qualification-summary.json`, which are not in `files/`. | check the source of those records (they sit in the main repo or another branch) |

No images, PDFs, fonts, binaries, vendored libraries, third-party license notices, or secrets or personal data were found. The only URLs are `example.com` test fixtures and links to the project's own repo and internal-discussion issue.

Clean branches: fix__credential-source-contradictions-20261018

Notes:
- `credential_binding_prototype.py` is synthetic, and its docstring says presence facts never contain or resolve secrets. I saw no secret values.
- I did not read `changes.patch` or `BRANCH.md`. Authorship and contributor-agreement questions are not covered here.
- The only network activity is in the source-check script, which uses a project-identifying User-Agent. I did not run it.

