---
title: Salesforce Agentforce
layer: L6
also_layers: [L1]
role: managed-platform
operated_by: provider-managed  # Salesforce (multi-tenant SaaS, inside the customer's Salesforce org)
license: proprietary (usage-billed; a free Salesforce Foundations tier is listed)
maturity: current product; "Agentforce 360" appears as a naming family on salesforce.com (Salesforce product page, accessed 2026-12-08); GA dates unknown
vendor: Salesforce
l6_test: met
---
# Salesforce Agentforce
Agentforce is Salesforce's agent layer on its CRM platform: customers build agents in Agentforce Builder (UI), with the Agent Script language, or with Salesforce CLI and VS Code ("Agentforce DX"), activate them in an org, and call them from Salesforce UIs, Slack or any REST client through the Agent API. Salesforce runs everything; agent data access runs through org permissions and the "Trust Layer". It is NOT a model API and not a general-purpose agent host: agents live in a Salesforce org and act mainly through Salesforce actions (flows, Apex, prompts). The suite also contains vendor-built agents that customers only switch on (those are L1); this page covers the build-and-invoke part.

## Where it sits
- Layer: [L6 Managed agent platform](../layers/l6-managed-agent-platform.md) (customer builds and invokes its own agents by API); also ships vendor agents at [L1](../layers/l1-application.md)
- Runs on: Salesforce platform; Atlas Reasoning Engine plans and evaluates steps (MARKETING wording)
- Speaks: REST Agent API (sessions, sync and streaming), MCP solutions, OAuth
- Alternatives (same layer): [Copilot Studio](copilot-studio.md), [watsonx Orchestrate](watsonx-orchestrate.md), [Azure AI Foundry Agent Service](azure-ai-foundry-agent-service.md), [Bedrock AgentCore](bedrock-agentcore.md)

## L6 test
| test | verdict | evidence | source + access date |
|---|---|---|---|
| T1 agent-specific execution service | met | Agent API: "access to your goal-oriented, autonomous AI agents from anywhere that can call a REST API"; agents run in the platform, session-based | https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api.html , 2026-12-08 |
| T2 agent lifecycle as service resource | met | Agents have an AGENT_ID and must be activated; headless development "Build, deploy, test, and operate agents from your IDE ... or CI/CD system"; deploy-between-orgs mechanics (metadata types) not read | .../agent-api-get-started.html ; .../agentforce/guide , 2026-12-08 |
| T3 agent-ops facility beyond inference | met | Sessions keep context; session key traces conversations in event logs; feedback endpoint | .../agent-api-lifecycle.html , 2026-12-08 |

Verdict: L6

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| What you deploy | Declarative agent config (topics/actions, Agent Script) built in Agentforce Builder or via CLI/VS Code; no user code container. Metadata-resource form: unread | VERIFIED (partial) | https://developer.salesforce.com/docs/ai/agentforce/guide (2026-12-08) |
| Frameworks accepted | Salesforce's own Atlas engine and Agent Script; no third-party framework | MARKETING / unknown | https://www.salesforce.com/agentforce/ (2026-12-08) |
| Session isolation | Create session (returns session ID), send messages sync or streaming, end session; caller supplies a UUID session key | VERIFIED | agent-api-get-started.html, agent-api-lifecycle.html (2026-12-08) |
| Memory | Context kept within a session; long-term memory: unknown | VERIFIED / unknown | agent-api-lifecycle.html |
| Identity / auth | External client app, OAuth client-credentials (any JWT-based token), scopes api, chatbot_api, sfap_api; `bypassUser` chooses agent-assigned user vs token user | VERIFIED | agent-api-get-started.html |
| Tool gateway / MCP | MCP solutions section links; details unread | UNVERIFIED | agentforce/guide |
| Observability | "Agentforce Observability" listed on product site; testing centre and tracing docs not read | MARKETING | https://www.salesforce.com/agentforce/ (2026-12-08) |
| A2A | Page text: "invoking Agentforce agents from other agents" via Agent API; A2A protocol support unknown. IBM's ADK lists Agentforce as a supported external agent provider | VERIFIED (invocation only) | agent-api.html |
| Pricing unit | Flex Credits $500 per 100k credits ("pay per action"); Conversations $2 per conversation (customer-facing); Agentforce User License $5/user/month plus credits; per-user add-ons $125-$175 | VERIFIED (pricing page) | https://www.salesforce.com/agentforce/pricing/ (2026-12-08) |
| Regions | Government Cloud uses api.gov.salesforce.com; others unknown | VERIFIED | agent-api-considerations.html |

## Limits and gotchas
- Agent API does not support agents of type "Agentforce (Default)".
- 120-second call timeout; a timeout returns HTTP 500.
- Agent API calls consume credits (see Salesforce Help "Generative AI Usage and Billing").
- Pricing page states it is for information and subject to change; contact sales for exact prices.
- Use the My Domain URL, not the lightning.force.com host.

## Run it locally?
No. Agents run in a Salesforce org. Development can be done from CLI and VS Code, but execution is hosted.

## Pricing
Checked 2026-12-08 · pricing page: https://www.salesforce.com/agentforce/pricing/ (USD list price; page also lists EUR/AUD/JPY/SEK/GBP)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Flex Credit (vendor: "Flex Credits", "Pay per Action") | pool drawn down by each agent Action (update a record, summarise a case, answer a question, run a prompt or flow) | $500 per 100k credits = $0.005/credit (CALCULATED: 500/100,000) | each action metered individually; no minimum stated | VERIFIED: "Flex Credits Pay per Action as you scale Agentforce. $ 500 USD/Per 100k Credits" | pricing page |
| Agentforce action | one executed action | 20 Flex Credits = $0.10 (CALCULATED: 20 × 0.005) | per action | VERIFIED: "Agentforce actions are 20 Flex Credits, while Agentforce Voice actions are 30 Flex Credits." | pricing page |
| Agentforce Voice action | one action on a voice channel | 30 Flex Credits = $0.15 (CALCULATED) | per action | VERIFIED (same sentence) | pricing page |
| Conversation (vendor: "Conversations") | one customer-facing agent conversation (flat price, alternative to Flex Credits) | $2 per conversation | per conversation; how a conversation is delimited is not defined on the page | VERIFIED: "$ 2 USD/Per conversation" | pricing page |
| Agentforce User License | per employee seat that may use agents | $5 /user/month, "(Requires Flex Credits)" | per user per month | VERIFIED: "Metered Agentforce usage for employees" | pricing page |
| Agentforce Coworker User License | standalone per-user Coworker SKU | $50 /user/month; "30 MBs of indexing per user per month" | per user per month | VERIFIED: "All Coworker searches included" | pricing page |
| Help Agent Resolutions | one resolved help case | $2 | per resolution | VERIFIED: "Help Agent Resolutions $ 2" (definition of "resolution" not on page) | pricing page |
| Agentforce add-on (Sales/Service/Field Service) | unmetered employee agent use for licensed users | $150 /user/month (Industries add-on $175; "Flat Fee Access" $125 /user/month) | per user per month | VERIFIED: "Unmetered Agentforce usage for employees" | pricing page |
| Max Edition | edition with Agentforce included | "from $550 user / month"; "2.75M Flex Credits per org per year" | per user per month | VERIFIED | pricing page |
| Model tokens | not a separate meter on the page: model use is inside the action price; no per-token rate listed | n/a | n/a | UNVERIFIED whether token usage is capped per action | pricing page |

**Modifiers:** none published for batch, cache, long-context, priority or region. Currency lists differ (e.g. GBP £400 per 100k credits). Buying models: Pre-Purchase ("Buy a set amount of usage for the full contract term and pay upfront"), Pre-Commit ("True-up at term end if usage is below commitment"; "Widely available later this year"), PayGo ("no upfront commitment ... Billed monthly in arrears"). Discount levels for larger commitments are not on the page ("The more you commit, the more value you unlock").
**Free tier and credits:** Salesforce Foundations $0 ("Agentforce Builder, Prompt Builder, Agent Script, Agentforce Coworker, Agentforce Vibes"); no free credit amount stated. Unused credits: "Unused Flex Credits do not roll over into subsequent subscription terms."
**Tier gates:** Conversations, add-ons and Agentforce 1 Editions are not sold with PayGo/Pre-Commit ("Conversation-based pricing, Agentforce add-ons and Agentforce 1 Editions are not available with these models"). "Flex Credits and Conversations will not be supported in the same org." Digital Wallet is free for customers with Digital-Wallet-enabled products.
**Limits that act like prices:** "There is no overage penalty. If you exceed your entitlement, your rate is your contracted rate billed monthly in arrears." Threshold alerts in Digital Wallet. Agent API call timeout 120 s (see Limits).
**Idle / hidden costs:** no idle or runtime-hour meter (not a hosted compute product). Credits for Data 360 and other consumption services are separate: "This example does not include other costs like Data 360 credits or other consumption services." Pricing page is "for information purposes only and is subject to change. Contact a sales representative for detailed pricing information." Agent API calls consume credits (Salesforce Help, not re-read).
**Scenarios (CALCULATED, list price, Flex Credits $0.005/credit, action = 20 credits = $0.10):**
- S1 (20 tool calls treated as 20 actions): platform 20 × $0.10 = $2.00 (400 credits). Per-conversation alternative: 1 × $2 = $2.00. Model tokens: not separately billed → $0 extra. Total $2.00 either way.
- S2 (1M in + 100k out, 50% cache): n/a, no token meter; cost depends on the number of actions (each $0.10) not on tokens.
- S3 (120,000 tool calls = 120,000 actions): 120,000 × $0.10 = $12,000/month; per-conversation: 6,000 × $2 = $12,000/month. Tokens $0 extra.
- S4: 10 × $5 = $50 (Agentforce User License; employees' own usage still draws Flex Credits, not estimated) + S3 $12,000 = $12,050/month. The 20M in + 2M out tokens cannot be priced (no token meter).
**Price history (last 12 months):** Wayback snapshot 2025-10-31 (closest to 2025-12-08; http://web.archive.org/web/20251031081813/https://www.salesforce.com/agentforce/pricing/) shows the same $500 per 100k credits, $2 per conversation, $5 per user per month and 20/30-credit actions. Those four numbers equal today's. Caveat: the page changed often in between (CDX lists 31 distinct digests since 2025-12-01, per pricing/reports/price-platforms-h1.md; 2026-03-07, 2026-05-07 and 2026-10-10 snapshots exist) and those snapshots were not read, so intermediate changes are not ruled out.

## Sources
- https://www.salesforce.com/agentforce/pricing/ (VERIFIED 2026-12-08, curl with browser UA; Pricing section)
- http://web.archive.org/web/20251031081813/https://www.salesforce.com/agentforce/pricing/ (VERIFIED-ARCHIVE, snapshot 2025-10-31)
- https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api.html (VERIFIED, 2026-12-08; fetch needed no browser User-Agent)
- https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api-get-started.html (VERIFIED, 2026-12-08)
- https://developer.salesforce.com/docs/ai/agentforce/guide/agent-api-considerations.html (VERIFIED, 2026-12-08)
- https://developer.salesforce.com/docs/ai/agentforce/guide (VERIFIED, 2026-12-08)
- https://www.salesforce.com/agentforce/pricing/ (VERIFIED, 2026-12-08)
