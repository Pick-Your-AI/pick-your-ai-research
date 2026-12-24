---
title: Custom GPTs, Gems and Claude Projects
layer: L2
also_layers: []
role: format
operated_by: provider-managed
license: proprietary
maturity: transitioning; GPTs retiring 2026-12-11, Gems removed 2026-12-17 (help pages, 2026-12-08)
vendor: multiple
---
# Custom GPTs, Gems and Claude Projects
Hosted, no-code agent configurations inside consumer chat apps: OpenAI's custom GPTs ([ChatGPT](chatgpt.md)), Google's Gems ([Gemini app](gemini-app.md)) and Claude Projects ([Claude apps](claude-apps.md)). Each lives in its vendor's account and none is portable between vendors. They are configurations inside a product, not open formats. As of 2026-12-08 the help pages show two of the three being wound down in favour of skills ([Agent Skills](agent-skills.md)).

## Where it sits
- Layer: [L2 Agent definition](../layers/l2-agent-definition.md) (hosted variant)
- Runs on: each vendor's chat app, backed by [GPT models](gpt-models.md), Gemini and [Claude models](claude-models.md).
- Alternatives (same layer): [AGENTS.md](agents-md.md), [Agent Skills](agent-skills.md), [CLAUDE.md and rules files](claude-md-and-rules-files.md) (local files instead of hosted).

## What it can express / who reads it
| row | detail | evidence | source |
|---|---|---|---|
| GPT: where configured | chatgpt.com Explore GPTs → Create (conversational or configuration view); web only | VERIFIED | https://help.openai.com/en/articles/8554397-creating-a-gpt (2026-12-08) |
| GPT: expressible | name, description, starters, instructions, up to 20 knowledge files (each ≤512 MB), recommended model, web search, image gen, canvas, Code Interpreter, apps, or actions (apps and actions not both) | VERIFIED | same |
| GPT: sharing / export | Share option; version history; no export; "Migrate to plugin" copies instructions into a skill and files into references; custom actions do not transfer | VERIFIED | same; https://help.openai.com/articles/20001519 |
| GPT: status | personal accounts cannot create or publish new GPTs; Enterprise creation ended 2026-10-26; standard retirement 2026-12-11; FedRAMP/deferrals 2027-02-28 | VERIFIED | same |
| Gem: where configured | gemini.google.com → Settings → Gems → New Gem | VERIFIED | https://support.google.com/gemini/answer/15146780 |
| Gem: expressible | name, instructions, knowledge files (device, Drive, NotebookLM notebook), citation toggle; tool/extension support unclear on the page | VERIFIED | same |
| Gem: sharing / export | shareable; no bulk export; recreate manually as a skill (skills download as .zip with SKILL.md) | VERIFIED | same; https://support.google.com/gemini/answer/18560919 |
| Gem: status | read-only 2026-11-17, removed 2026-12-17 (personal 18+); Workspace business Mar 2027, education Jun 2027 | VERIFIED | https://support.google.com/gemini/answer/18560919 |
| Project: where configured | Claude UI; Free users up to five projects | VERIFIED | https://support.claude.com/en/articles/9517075-what-are-projects |
| Project: expressible | project instructions and knowledge files; RAG (paid plans) extends capacity "up to 10x" | VERIFIED | same; RAG article 11473015 |
| Project: sharing / export | classic projects on Team/Enterprise: "Can view"/"Can edit"; beta projects not shareable; no export described | VERIFIED | same |
| Project: status | new beta (single conversation with parallel cloud threads) rolling out on Pro/Max/Ultra; docs at code.claude.com/docs/en/claude-projects (not read) | VERIFIED | same |

## Limits and gotchas
- Lock-in: no portable export from any of the three; only migration into the vendor's own skills.
- Dates are moving; GPTs retire three days after this check. Re-verify before relying.
- File limits for Gems and Projects not stated on the pages read: unknown.
- Gem files over 100 MB and some types (GitHub, audio, video, legacy Office, archives) do not transfer to skills.
- Actions (OpenAPI) are GPT-only and are lost in migration.

## Run it locally?
No; these are provider-managed. The local analogue is files such as AGENTS.md and skills.

## Pricing
Checked 2026-12-08 · pricing page: none of its own; the format is a feature of ChatGPT plans ([ChatGPT](chatgpt.md)) and Gemini plans ([Gemini app](gemini-app.md)). Not a free/open format: hosted-product features, no licence.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Plan gate: create/publish a custom GPT | who may author a GPT | "New GPT creation and publishing are not available on personal ChatGPT accounts, including Free, Go, Plus, and Pro." / "New GPT creation ended on October 26, 2026 for affected Enterprise workspaces, with the exception of FedRAMP workspaces." Existing GPTs "remain available to use" and editable "if existing plan and permission requirements are met"; after migration "the original GPT becomes read-only". | no separate fee | VERIFIED | https://help.openai.com/en/articles/8554397-creating-a-gpt, 2026-12-08 |
| Usage of a GPT | chat turns of whoever runs it | counts against the user's own ChatGPT plan allowance / credits; no per-GPT meter found | per plan | UNVERIFIED (my inference; no explicit quote read) | - |
| Plan gate: create a Gem | who may author a Gem | not stated on the pages fetched (gemini.google/subscriptions, Gemini Help "Gems" article returned no plan statement) - UNVERIFIED | - | UNVERIFIED | https://gemini.google/subscriptions/, https://support.google.com/gemini/answer/15146780, 2026-12-08 |

**Modifiers:** none (no metering). A GPT with "apps or actions" still bills the called service separately (see page body). GPT creation is being retired in favour of plugins/skills ("Migrate to plugin" in the body above).
**Free tier and credits:** using someone's existing GPT is available on personal plans; creating is not (see gate row).
**Tier gates:** creation retired on personal plans and ended for affected Enterprise workspaces 2026-10-26; migration "uses the latest published version; drafts and unpublished edits do not transfer".
**Limits that act like prices:** knowledge files up to 20 per GPT, each <=512 MB (body table). Gems: file limits not stated.
**Idle / hidden costs:** the instructions and retrieved knowledge are added to the context of every conversation turn, so they consume the user's token/allowance budget each turn; I could not quote a character limit for instructions on the page read, so no token estimate is given (UNVERIFIED).
**Price history (last 12 months):** creation ended on personal accounts and Enterprise (2026-10-26 for Enterprise; date for personal accounts not quoted) - VERIFIED on the help page; Wayback not checked.

**Scenarios:** S1-S3 n/a (a format, not a runtime). S4: 10 x ChatGPT Business seat ($20 annual / $25 monthly) buys use of existing GPTs, not creation of new ones - see [ChatGPT](chatgpt.md).

## Sources
- https://help.openai.com/en/articles/8554397-creating-a-gpt (pricing/gating facts, 2026-12-08)
- https://gemini.google/subscriptions/ (no Gems gate found, 2026-12-08)
- https://support.google.com/gemini/answer/15146780 (2026-12-08)
- https://help.openai.com/en/articles/8554397-creating-a-gpt ; https://help.openai.com/articles/20001519 (2026-12-08)
- https://support.google.com/gemini/answer/15146780 ; https://support.google.com/gemini/answer/18560919 (2026-12-08)
- https://support.claude.com/en/articles/9517075-what-are-projects (2026-12-08)
