---
title: promptfoo
layer: L5
also_layers: []
role: supporting-service
operated_by: hybrid
license: open-source (MIT)
maturity: GA (README, 2026-12-08, github.com/promptfoo/promptfoo)
vendor: OpenAI (acquired Promptfoo, Inc.; announced 2026-03-09)
---
# promptfoo
promptfoo is a command-line tool and library for evaluating and red-teaming LLM applications: you write test cases and assertions in a config file, run them against one or more models or your own app, and view a results matrix or a vulnerability report. Developers run it locally or in CI. Ownership changed in 2026: Promptfoo, Inc. agreed to be acquired by OpenAI (announced 2026-03-09), and the repository README now says "Promptfoo is now part of OpenAI. Promptfoo remains open source and MIT licensed." It is NOT a tracing backend, an agent framework or a model gateway; it tests them. The company also sells hosted and enterprise products (red teaming, guardrails, MCP proxy), so `operated_by` is `hybrid`: open-source tool run locally plus a vendor-run service.

## Where it sits
- Layer: [L5 Tools and supporting services](../layers/l5-tools-services.md) (eval / red-team tool)
- Runs on: Node.js (npm, brew, pip wrapper) on a developer machine or in CI
- Tests: apps built on [OpenAI Agents SDK](openai-agents-sdk.md), [LangChain](langchain.md) and others, plus raw model APIs
- Alternatives (same layer, by function): [Braintrust](braintrust.md) (evals), [Langfuse](langfuse.md) (evals + tracing), [Arize Phoenix](arize-phoenix.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Evals and red teaming | CLI and library for "evaluating and red-teaming LLM-based apps"; compare models side by side; CI/CD checks; code scanning of pull requests for LLM security issues | VERIFIED | https://raw.githubusercontent.com/promptfoo/promptfoo/main/README.md, 2026-12-08 |
| Local-first | README: evals "run 100% locally - your prompts never leave your machine" (vendor claim; the model calls themselves go to whatever provider you configure) | MARKETING | https://raw.githubusercontent.com/promptfoo/promptfoo/main/README.md, 2026-12-08 |
| Install | `npm install -g promptfoo`, `brew install promptfoo`, `pip install promptfoo`, or `npx promptfoo@latest`; `promptfoo eval`, `promptfoo view` | VERIFIED | same README, 2026-12-08 |
| Licence | MIT per README badge and statement; LICENSE file not opened: unknown whether any directories differ | VERIFIED (README) | https://github.com/promptfoo/promptfoo, 2026-12-08 |
| Ownership | Blog by the co-founders, dated 2026-03-09: agreed to be acquired by OpenAI; open source to stay; "closing ... subject to customary closing conditions"; products integrated "within the model and infrastructure layers". Price undisclosed | VERIFIED (vendor blog); SECONDARY (press) | https://www.promptfoo.dev/blog/promptfoo-joining-openai/ ; https://techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/, 2026-12-08 |
| MCP | Site lists an "MCP Proxy" product (secure proxy for MCP traffic), part of the commercial offering; whether an MCP server for promptfoo itself exists: unknown | MARKETING | https://www.promptfoo.dev/mcp/ (navigation text only), 2026-12-08 |
| OTel / tracing | Tracing or OTel GenAI support not verified: unknown | UNVERIFIED | n/a, 2026-12-08 |
| Pricing / self-host | Pricing page exists; free-tier limits and enterprise self-host details not read: unknown | UNVERIFIED | https://www.promptfoo.dev/pricing/, 2026-12-08 |

## Limits and gotchas
- Vendor is now OpenAI. The README and blog promise continued MIT licensing and support for multiple providers; neutrality over time is not verifiable from sources read.
- Blog dated before closing; this wiki found a README statement "now part of OpenAI" but did not read a closing announcement.
- It is a test harness, not a runtime monitor: no production trace storage.
- Red-team results depend on the attacker and grader models you configure; the README lists many providers but behaviour per provider was not tested.

## Run it locally?
Yes: `npx promptfoo@latest init` then `promptfoo eval` and `promptfoo view` run entirely on your machine and call whichever model API (or local model such as Ollama, listed as supported) you configure with your own keys.

## Pricing
Checked 2026-12-08 · pricing page: https://www.promptfoo.dev/pricing/. Open source (MIT per front matter, README), "Community - Free Forever": "Run locally or self-host on your own infrastructure". Paid tiers are contact-sales only; no prices are published.
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Probe (red-team) | "A probe is a single request made to your target system during red team testing." Meter exists because "Certain red teaming plugins require inference for dynamic test generation and grading." | Community: "Red teaming (10k probes/month)" free; "The open-source Community version includes up to 10k probes per month at no charge." Enterprise: "can purchase additional probes for larger scale testing" - price not published | monthly cap | VERIFIED | https://www.promptfoo.dev/pricing/, 2026-12-08 |
| Enterprise plan | Hosted/managed team features | "Custom" - "Enterprise pricing is customized based on your team's size and needs. Contact us for a personalized quote." | contact sales | VERIFIED (no price) | https://www.promptfoo.dev/pricing/, 2026-12-08 |
| On-Premise plan | Deployment on your own infrastructure | "Custom" | contact sales | VERIFIED (no price) | https://www.promptfoo.dev/pricing/, 2026-12-08 |
**Modifiers:** none published. Evals (non-red-team) are not metered on the page; model calls to your own providers are billed by those providers (L7), not by Promptfoo.
**Free tier and credits:** Community: all LLM evaluation features, all model providers and integrations, red teaming up to 10k probes/month, vulnerability scanning, community support. No expiry stated.
**Tier gates:** Enterprise only: custom red-teaming limits, team sharing, continuous monitoring, centralized dashboard, SSO and granular permissions, Promptfoo API access, webhooks, managed cloud deployment, priority support and SLA. On-Premise adds: own-infrastructure deployment, complete data isolation, dedicated runner, assigned deployment engineer.
**Limits that act like prices:** 10k red-team probes/month on Community (the page does not say whether it hard-stops or throttles past the cap).
**Idle / hidden costs:** Red-team runs generate and grade attacks with inference; the free allowance is capped at 10k probes. Target-system and grader model calls are billed by your model provider. Ownership: acquired by OpenAI (announced 2026-03-09, see above); no pricing change noted on the page.
**Price history (last 12 months):** no change found (VERIFIED-ARCHIVE, raw snapshots of https://www.promptfoo.dev/pricing/ dated 2025-11-22, 2026-03-10, 2026-06-06 and 2026-09-20 read as text on 2026-12-08; the first is 16 days before 2025-12-08). All four show Community "Free Forever" with "Red teaming (10k probes/month)" and "Community support", Enterprise "Custom", On-Premise "Custom", and no dollar amount anywhere on the page. Snapshots: http://web.archive.org/web/20251122030610/https://www.promptfoo.dev/pricing/ , http://web.archive.org/web/20260310010907/https://www.promptfoo.dev/pricing/ , http://web.archive.org/web/20260606170959/https://www.promptfoo.dev/pricing/ , http://web.archive.org/web/20260920005642/https://www.promptfoo.dev/pricing/

## Sources
1. https://github.com/promptfoo/promptfoo (README), accessed 2026-12-08
2. https://www.promptfoo.dev/blog/promptfoo-joining-openai/, accessed 2026-12-08
3. https://techcrunch.com/2026/03/09/openai-acquires-promptfoo-to-secure-its-ai-agents/ (found by search; not fetched), accessed 2026-12-08
4. https://www.promptfoo.dev/docs/intro/ (linked from README; not fetched), accessed 2026-12-08
5. https://www.promptfoo.dev/pricing/, accessed 2026-12-08
6. Wayback snapshots (accessed 2026-12-08): http://web.archive.org/web/20251122030610/https://www.promptfoo.dev/pricing/ ; http://web.archive.org/web/20260310010907/https://www.promptfoo.dev/pricing/ ; http://web.archive.org/web/20260606170959/https://www.promptfoo.dev/pricing/ ; http://web.archive.org/web/20260920005642/https://www.promptfoo.dev/pricing/
