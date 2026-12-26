---
title: Pricing compared - L0 surfaces, L1 apps and coding agents, L2 agent-definition formats
---
# Pricing compared: L0 surfaces, L1 applications, L2 agent-definition formats

Checked 2026-12-08. Hubs: [Pricing hub](../pricing.md) · [Meters glossary](../meters-glossary.md).
Every rate below comes from the "## Pricing" section of the linked product page, where it is quoted word for word
with its URL. Evidence labels: VERIFIED, VERIFIED-ARCHIVE, SECONDARY, CALCULATED, UNVERIFIED.

**The short version.** In this band the vendors sell a **seat** (a monthly or annual subscription per person), but what
they count is an **allowance**: a 5-hour or weekly usage window, a credit pool, a number of tasks a day, or fair use.
Almost none of them publish how many tokens fit in that allowance. Above the allowance, the bill moves to tokens at API
rates (Claude usage credits, GitHub AI Credits, Devin/Windsurf on-demand credits, Grok Build third-party usage, ChatGPT
credits). For agents running all day, the seat price matters less than the tokens. Every product that can run S3
costs about **$1,200 a month at frontier-model token rates**, whatever its seat costs.

## L0 end-user surfaces
L0 holds surface *kinds* (chat window, IDE pane, CLI, voice, messaging bot), not products
([L0 End-user surface](../layers/l0-end-user-surface.md)). No surface is priced on its own: the chat window, the
CLI or the IDE pane comes with an L1 subscription. The same Claude, ChatGPT, Copilot or Grok seat covers its web, desktop,
mobile, CLI and IDE surfaces, and they all draw from **one** allowance. Example: "Claude Code is included in all paid plans. It
shares the same usage limits as the rest of your plan" ([Claude Code](../products/claude-code.md)). The exceptions are add-ons that the L1 product meters
separately, for example per-minute voice in Codex ("$0.05/min; 1.25 credits/min",
[OpenAI Codex](../products/openai-codex.md)).

## Meters
| product | meter (vendor's name) | function it measures | headline rate (VERIFIED on the product page unless marked) | page |
|---|---|---|---|---|
| ChatGPT | seat (Free / Go / Plus / Pro 100-200-500 / Business / Enterprise) + credits | one user's access + usage window; credits for extra Codex/Work/deep-research use | Go $8/month; Plus $20/month; Pro $100, $200 or $500/month; Business $20/user/month annual, $25 monthly (min 2); Enterprise contact sales | [ChatGPT](../products/chatgpt.md) |
| OpenAI Codex | ChatGPT seat + Credits per 1M tokens | coding-agent model usage beyond the plan allowance | e.g. GPT-6.2 Sol 50 / 2.5 / 250 credits per 1M input / cached / output tokens; credit USD price UNVERIFIED | [OpenAI Codex](../products/openai-codex.md) |
| OpenAI AgentKit | tool call, GB-day, container session (+ model tokens via API) | agent tools: web search, file search, storage, code containers | web search $10.00 / 1k calls; file search $2.50 / 1k calls; storage $0.10 / GB-day (1 GB free); 1 GB container $0.03 per 20-minute session | [OpenAI AgentKit](../products/openai-agentkit.md) |
| GitHub Copilot | seat + GitHub AI Credits | completions free; chat/agents billed by model tokens converted to credits | Pro $10, Pro+ $39, Max $100/month; Business $19, Enterprise $39 per granted seat/month; "1 AI credit = $0.01 USD"; Sonnet 5.5 $2.00 in / $10.00 out per 1M tokens | [GitHub Copilot](../products/github-copilot.md) |
| Copilot coding agent | AI Credits + Actions/cloud minutes | model use + the runner that executes the session | credits as Copilot; Linux 2-core runner $0.006/minute, rounded up per job | [Copilot coding agent](../products/github-copilot-coding-agent.md) |
| Microsoft 365 Copilot | seat (user/month, paid yearly) | Copilot inside Word/Excel/Teams/Outlook | Copilot Business $18.00 user/month paid yearly ("Originally starting from $21.00"); bundles $23.50 and $32.00 | [Microsoft 365 Copilot](../products/microsoft-365-copilot.md) |
| Copilot Studio | Copilot Credit (pack or pay-as-you-go) | each answer, grounding, tool tokens, flow action | pack of 25,000 credits $200.00/month; generative answer 2 credits; standard prompt tool 1.5 credits per 1,000 tokens; PAYG per-credit rate UNVERIFIED | [Copilot Studio](../products/copilot-studio.md) |
| Claude apps | seat (Pro / Max / Ultra / Team Standard / Team Premium / Enterprise) + usage credits | 5-hour and weekly usage windows; extra usage at API rates | Pro $17/month annual, $20 monthly; Max $100; Ultra $200; Team Standard $20 annual / $25 monthly per seat; Premium $100 / $125; Enterprise US$20/seat/month + usage at API rates, 20-seat minimum | [Claude apps](../products/claude-apps.md) |
| Claude Code | same Claude seat (or API tokens if an API key is set) | coding-agent usage inside the same window | as Claude apps; with `ANTHROPIC_API_KEY` set, billed per token on the Anthropic API | [Claude Code](../products/claude-code.md) |
| Gemini app | Google AI plan seat | Gemini app access, "compute-based" limits | AI Plus $4.99, AI Pro $19.99, AI Ultra 5x $99.99, Ultra 20x $199.99 per month | [Gemini app](../products/gemini-app.md) |
| Gemini CLI | model requests per user per day (Code Assist licence) or API tokens | agent-loop model calls | Standard 1,500, Enterprise 2,000 requests/user/day; API-key free tier 250/day; licence price UNVERIFIED | [Gemini CLI](../products/gemini-cli.md) |
| Gemini Enterprise | seat | named user of the agent workspace | "Starting at: $30 USD per seat per month"; Business "Starting at: $14"; per-edition split UNVERIFIED | [Gemini Enterprise](../products/gemini-enterprise.md) |
| Jules | Daily Tasks (rolling 24h), Concurrent Tasks | agent tasks in a cloud VM | free 15 / Pro 100 / Ultra 300 tasks a day; price = the Google AI plan | [Jules](../products/google-jules.md) |
| Apple Intelligence | none (device-gated) | on-device + Private Cloud Compute | $0 with eligible hardware | [Apple Intelligence](../products/apple-intelligence.md) |
| Cursor (Grok Build) | seat + weekly pool; third-party usage; "Grok Build Token Rate" | agent usage; third-party model tokens; surcharge | Plus $8, Premium $30, Super $100, Ultra $200 per month; Token Rate $0.25 / 1M tokens on Teams (BYOK too) | [Cursor](../products/cursor.md) |
| Grok | X subscription seat + shared pool | chat, Grok Build, API access | Plus $8, Premium $30, Super $100 per month | [Grok](../products/grok.md) |
| Windsurf (Devin Desktop) | plan quota (daily + weekly) + on-demand credits | agent and IDE usage | Pro $20, Max $200 per month; Teams "flat $80/month for up to 100 members" | [Windsurf](../products/windsurf.md) |
| Devin | same plans; ACU on Enterprise | agent sessions (model + VM) | as Windsurf; extra usage "at API pricing"; ACU price contact sales | [Devin](../products/devin.md) |
| Perplexity | seat + weekly/monthly limits + Computer credits | searches, research, Comet, agent tasks | Pro $17/month and Max $167/month billed annually; Enterprise Pro $40/seat/month or $400/year | [Perplexity](../products/perplexity.md) |
| Le Chat (Mistral Vibe) | seat, fair-usage limits | chat + coding usage | Pro $14.99/month; Team $24.99/user/month; students $5.99 | [Le Chat](../products/le-chat.md) |
| Relevance AI | Action + Vendor Credit | tool runs + pass-through LLM/tool cost | Pro $19 annual / $29 monthly; Team $234 / $349; extra "$80 per 1,000 Actions"; "$20 per 10,000 Vendor Credits" | [Relevance AI](../products/relevance-ai.md) |
| ServiceNow AI Agents | assist (Now Assist) | each generative interaction or agent task | contact sales (SECONDARY only) | [ServiceNow AI Agents](../products/servicenow-ai-agents.md) |
| aider | none (Apache-2.0) | - | free; cost = model API | [aider](../products/aider.md) |
| AnythingLLM | Cloud instance month | one hosted instance | desktop free (MIT); Cloud Basic $50/month, Pro $99/month; Enterprise contact sales | [AnythingLLM](../products/anythingllm.md) |
| Cline | none (Apache-2.0); Enterprise | - | free; Enterprise contact sales; Teams $20/user no longer listed | [Cline](../products/cline.md) |
| goose | none (Apache-2.0) | - | free; cost = model API | [goose](../products/goose.md) |
| Hermes Agent | Nous Portal subscription ("Shared", "5x Plus", "10x Plus") + cloud machine | model usage + hosted agent | MIT software; Plus $20, Super $100, Ultra $200 per month; PAYG rates UNVERIFIED | [Hermes Agent](../products/hermes-agent.md) |
| Jan | none (Apache-2.0) | - | free; cost = local hardware or model API | [Jan](../products/jan.md) |
| LibreChat | none (MIT) | - | free; cost = model API | [LibreChat](../products/librechat.md) |
| LM Studio | subscription (cloud allowance) + cloud credits | cloud inference on hosted models | app free; Bionic+ $20/month, Pro $100/month; credit rate UNVERIFIED | [LM Studio](../products/lm-studio.md) |
| Open WebUI | end users in a rolling 30 days (licence clause) | branding-removal threshold | free under the Open WebUI License up to 50 users; Enterprise licence contact sales | [Open WebUI](../products/open-webui.md) |
| OpenClaw | none (MIT) | - | free; cost = model API | [OpenClaw](../products/openclaw.md) |
| opencode | Zen per-token; Go subscription (5-hour / weekly / monthly limits) | model usage | MIT software; Zen e.g. Claude Sonnet 5.5 $2 in / $10 out per 1M; Go $10, Go Plus $40, Go Teams $20/member (min 2) | [opencode](../products/opencode.md) |
| AGENTS.md | none (MIT spec) | tokens it adds to every request | free | [AGENTS.md](../products/agents-md.md) |
| Agent Skills | none (open spec) | ~100 metadata tokens per installed skill per session | free; needs a host plan (e.g. Claude Pro+) | [Agent Skills](../products/agent-skills.md) |
| CLAUDE.md and rules files | none | context tokens per session | free; Claude docs advise "under 200 lines" | [CLAUDE.md and rules files](../products/claude-md-and-rules-files.md) |
| Claude Code plugins | none | plugin name + description tokens per turn | free; needs a Claude Code plan | [Claude Code plugins](../products/claude-code-plugins.md) |
| Custom GPTs and Gems | plan gate | who may create/publish | GPT creation "not available on personal ChatGPT accounts" (Business/Enterprise rules on the page); Gems gate UNVERIFIED | [Custom GPTs and Gems](../products/custom-gpts-and-gems.md) |

## Scenarios S1-S4
All cells are CALCULATED (formulas in Workings) or n/a. "Ref" = the reference token rate R below. A seat product
whose allowance in tokens is not published gets "included*": the work is covered until the window runs out, and
nobody can say from public pages how many sessions that is.

| product | S1 agent session | S2 RAG answers | S3 always-on agent (month) | S4 10-person team + S3 (month) |
|---|---|---|---|---|
| ChatGPT | included* (Codex allowance) | n/a (app) | n/a in app; via Codex credits / API $1,200 | $200 seats (annual) + $1,200 = **$1,400** ($1,450 monthly billing) |
| OpenAI Codex | 5 credits ($0.20 at USD API rate) | 51.25 credits (indicative) | 30,000 credits = $1,200 | $200 + $1,200 = **$1,400** |
| OpenAI AgentKit | $0.20 web-search fees + $0.20 tokens = $0.40 | $2.05 tokens (file-search fees if used) | $1,200 search fees + $1,200 tokens = $2,400 | n/a (no seats; S3 only = $2,400) |
| GitHub Copilot | 20 credits = $0.20 | 205 credits = $2.05 | 120,000 credits = $1,200 | $190 seats + $1,070 overage = **$1,260** |
| Copilot coding agent | $0.20 + $0.06 runner = $0.26 | n/a | $1,200 + $360 runner = $1,560 | $190 + $1,070 + $360 = **$1,620** |
| Microsoft 365 Copilot | n/a (agent use bills in Copilot Studio) | n/a | n/a | $180 seats (+ base M365 plan, not priced here); S3 see Copilot Studio |
| Copilot Studio | 102 credits = $0.82 | 900 credits = $7.20 | 612,000 credits = $4,896 (25 packs = $5,000 prepaid) | n/a seats; S3 = $4,896-$5,000 |
| Claude apps | included* | n/a (API) | n/a in app; API $1,200 | $200 seats (annual) + $1,200 API = **$1,400** ($1,450 monthly billing) |
| Claude Code | included* (or $0.20 on API key) | n/a | API $1,200 | $200 + $1,200 = **$1,400** |
| Gemini app | included* | n/a | n/a | $199.90 (10 individual AI Pro seats; no team plan); S3 n/a |
| Gemini CLI | ~21 requests of a 1,500/day cap | n/a | ~4,200 requests/day > 2,000 cap: needs API (n/a here) | n/a (licence price UNVERIFIED) |
| Gemini Enterprise | n/a | n/a | n/a | $140 (Business, "starting at") or $300 (Enterprise "starting at"); S3 n/a |
| Jules | 1 daily task | n/a | 200 tasks/day: needs Ultra ($99.99) | $199.90 (10 AI Pro) + $99.99 (1 Ultra for S3) = **$299.89** |
| Apple Intelligence | n/a | n/a | n/a | n/a ($0 software, hardware-gated) |
| Cursor (Grok Build) | $0.20 Ref + $0.017 Token Rate = $0.217 | $2.05 + $0.275 = $2.325 | $1,200 + $102 = $1,302 | $300 seats + $1,302 = **$1,602** |
| Grok | n/a (agent work = Grok Build) | n/a | n/a | $300 (10 Premium); S3 see Cursor row |
| Windsurf (Devin Desktop) | included* or $0.20 at API list (Ref) | n/a ($2.05 token-equivalent) | $1,200 | $80 + $1,180 top-ups = **$1,260** |
| Devin | included* or $0.20 (Ref; + VM, not quantified) | n/a | $1,200 | **$1,260** (same plans as Windsurf) |
| Perplexity | n/a | n/a | n/a | $400 (10 Enterprise Pro, $4,000/yr); S3 n/a |
| Le Chat | n/a | n/a | n/a | $249.90 (10 Team); S3 n/a |
| Relevance AI | 20 Actions ($1.60 past allowance) + $0.20 tokens | $2.05 tokens (Vendor Credits) | $349 + $9,040 Actions + $1,200 tokens = $10,589 | $349 + $9,040 + $1,190 tokens = **$10,579** |
| ServiceNow AI Agents | n/a (contact sales) | n/a | n/a | n/a (contact sales) |
| aider, goose, LibreChat, OpenClaw, Cline (OSS), Open WebUI (≤50 users) | $0.20 (Ref, own API key) | $2.05 | $1,200 | $0 software + $60 + $1,200 = **$1,260** |
| Jan, LM Studio (local models) | $0 marginal (own hardware) | $0 marginal | $0 marginal (hardware + power not priced here) | $0 software; LM Studio cloud: 10 x Bionic+ = $200 |
| AnythingLLM | $0.20 (Ref) | $2.05 | $1,200 | $50 Cloud Basic + $1,260 = **$1,310** |
| Hermes Agent | included* (Portal Plus) | n/a | fit in Plus cloud agent UNVERIFIED | $200 (10 x Plus) + PAYG beyond allowance (rate UNVERIFIED) |
| opencode (Zen) | $0.20 | $2.05 | $1,200 | $1,260 + top-up fee $58.27 = **$1,318.27** (Go Teams alternative 10 x $20 = $200, S3 does not fit) |
| AGENTS.md, Agent Skills, CLAUDE.md/rules, Claude Code plugins, Custom GPTs and Gems | n/a (format; cost = tokens it adds) | n/a | n/a | n/a |

## Workings
**Reference token rate R** (used wherever a product bills tokens at a frontier model's API price or lets you bring
your own key): Claude Sonnet 5.5 at **$2.00 / 1M input tokens, $0.10 / 1M cache-read tokens, $10.00 / 1M output
tokens**. I read it on claude.com/pricing on 2026-12-08 ("Sonnet 5.5 ... Read $0.10 / MTok Write $2.50 / MTok Input $2 /
MTok Output $10 / MTok"), and GitHub's billing doc lists the same figures ("Claude Sonnet 5.5 ... $2.00 $0.10 $2.50
$10.00"). opencode Zen and Grok Build list the same Sonnet 5.5 rates on their pages. GPT-6.2 Sol (Codex, Copilot)
is also $2.00 / $10.00 at ≤ 272K tokens. Token rates on the L7 pages:
[Anthropic API](../products/anthropic-api.md), [OpenAI API](../products/openai-api.md).
- S1 tokens = 60,000 x $2/1M + 8,000 x $10/1M = $0.12 + $0.08 = **$0.20**.
- S2 tokens = 500,000 x $2/1M + 500,000 x $0.10/1M + 100,000 x $10/1M = $1.00 + $0.05 + $1.00 = **$2.05**.
- S3 tokens = 360M x $2/1M + 48M x $10/1M = $720 + $480 = **$1,200** (no caching assumed).
- S4 people tokens = 20M x $2/1M + 2M x $10/1M = $40 + $20 = **$60**; S4 token total with S3 = $1,260.

**Seat sums** (10 seats, cheapest team-capable plan, rates VERIFIED on each page): ChatGPT Business 10 x $20 = $200
(annual) / 10 x $25 = $250 (monthly). Claude Team Standard 10 x $20 = $200 / 10 x $25 = $250 (Enterprise is not
allowed: 20-seat minimum). Copilot Business 10 x $19 = $190. M365 Copilot Business 10 x $18 = $180. Gemini AI Pro
10 x $19.99 = $199.90. Gemini Enterprise Business 10 x $14 = $140, Enterprise 10 x $30 = $300. Grok Build / Grok
Premium 10 x $30 = $300 ("Plus isn't available for teams"). Windsurf/Devin Teams $80 flat. Perplexity Enterprise Pro
10 x $40 = $400. Le Chat Team 10 x $24.99 = $249.90. Relevance AI Team $349 per organization (monthly billing).
Hermes Plus 10 x $20 = $200. LM Studio Bionic+ 10 x $20 = $200. opencode Go Teams 10 x $20 = $200.

**Per product**
- Codex: S1 = 60k x 50/1M + 8k x 250/1M = 3 + 2 = 5 credits; S2 = 0.5 x 50 + 0.5 x 2.5 + 0.1 x 250 = 51.25 credits;
  S3 = 6,000 x 5 = 30,000 credits. The USD figures use the page's USD API rate ($2 / $10 per 1M), because the price of
  a credit is UNVERIFIED.
- AgentKit: S1 = 20 calls x $10/1,000 = $0.20 in web-search fees + $0.20 tokens; S3 = 120,000 x $10/1,000 = $1,200 in
  fees + $1,200 tokens (search content tokens are "billed at model rates" on top, not counted).
- GitHub Copilot: credits = USD / $0.01. Business pool = 10 x 1,900 = 19,000 credits ($190). S4 usage = 6,000
  (people) + 120,000 (S3) = 126,000 credits; overage = 126,000 - 19,000 = 107,000 x $0.01 = $1,070; total $190 +
  $1,070 = $1,260. This works only if admins allow paid usage. Otherwise "Copilot pauses until the next cycle".
- Copilot coding agent: runner time S1 = 10 min x $0.006 = $0.06; S3 = 6,000 x 10 = 60,000 min x $0.006 = $360 (Linux
  2-core runner assumed; included minutes not deducted, since the allowance size is UNVERIFIED).
- Copilot Studio (standard prompt tool, 1.5 credits / 1,000 tokens; cache reads not billed; pack price $200 / 25,000
  = $0.008 per credit): S1 = 68 x 1.5 = 102 credits x $0.008 = $0.816; S2 = (500k + 100k) / 1,000 x 1.5 = 900 credits =
  $7.20; S3 = 6,000 x 102 = 612,000 credits = $4,896. Bought as packs: ceil(612,000 / 25,000) = 25 packs = $5,000.
  This assumes the whole token flow runs through one standard prompt tool. Answers and flow actions add more.
- Claude apps / Claude Code: S3 runs on the API at R = $1,200. Team includes "Up to $500 per month in pooled API
  credits", which could offset part of that. It is not deducted here, because the amount is "up to" and its
  conditions are UNVERIFIED.
- Gemini CLI: S1 = 20 tool calls + 1 ≈ 21 model requests (assumption: one request per step); S3 = 200 x 21 = 4,200 a day.
- Jules: S3 = 200 tasks a day (one session = one task, assumed) > Pro 100, ≤ Ultra 300; the cheapest Ultra is
  $99.99 (which Ultra tier includes Jules: UNVERIFIED).
- Cursor / Grok Build (Teams): Token Rate $0.25 per 1M tokens on third-party usage. S1 = 68k x $0.25/1M = $0.017;
  S2 = 1.1M x $0.25/1M = $0.275 (cache reads are charged, because $0.10 is not "strictly below $0.10"); S3 = 408M x
  $0.25/1M = $102. S4 assumes the 10 people's own usage stays inside their weekly pools (pool size unpublished).
- Windsurf / Devin: "The subscription is added to your team's shared on-demand credits each month" (devin.ai/pricing,
  2026-12-08), so S4 cash = $60 + $1,200 =
  $1,260, of which $80 is the subscription and $1,180 is top-ups. Extra usage is "at API pricing" (rate table not
  read, so R is used).
- Relevance AI: S1 = 20 x $0.08 = $1.60 beyond the allowance; S3 Actions = 120,000 - 7,000 (Team) = 113,000 x
  $0.08 = $9,040; + Team $349 + tokens $1,200 (R, via Vendor Credits at wholesale or BYOK) = $10,589. S4 = $349 +
  $9,040 + ($1,260 tokens - $70 included Vendor Credits) = $10,579.
- opencode Zen: top-up fee 4.6% + $0.31. One top-up of $1,260: 0.046 x 1,260 + 0.31 = $58.27. If the docs' $0.20
  cache read is right instead of the Zen page's $0.10, S2 = $2.10.
- AnythingLLM: Cloud Basic $50 per instance (no seat meter) + tokens $1,260.

## What the pricing pages don't tell you
1. **The allowance is the real price, and it is unpublished.** Claude: "no fixed message count", and "we may limit your
   usage in other ways, such as weekly and monthly caps or model and feature usage, at our discretion". ChatGPT Pro:
   Codex/Work figures "do not represent published plan quotas". Perplexity individual plans: "average use" vs
   "advanced use". Le Chat: "Subject to fair usage limits". Microsoft: "Usage is limited to fair usage limits.
   Microsoft reserves the right to update the limits". You cannot tell from any public page whether 2M input + 200k
   output tokens per person per month fits a seat.
2. **An environment variable can switch the bill.** "An `ANTHROPIC_API_KEY` set in the environment makes Claude Code
   bill the API instead of the subscription" (support.claude.com, on [Claude apps](../products/claude-apps.md)).
3. **Bundled API credits can't be spent where you'd expect.** Max includes "$100 a month in API credits", but they
   "can't be used in Claude Code or the Claude apps, including for usage credits".
4. **Minimums and annual lock-in.** Claude Enterprise "US$20/seat/month + tax, billed annually, 20 seat minimum";
   ChatGPT Business "2+ users, billed annually" for the $20 price; M365 Copilot Business $18 is "user/month, paid
   yearly"; Perplexity: "Annual billing for Max is only available on perplexity.ai" (not through app stores); Claude
   Max and Ultra: "Both plans are billed monthly" (no annual discount).
5. **Expiring credits.** ChatGPT Business/Enterprise credits "are valid for 12 months after purchase. Credits purchased
   in Japan after November 13, 2026 expire 180 days from purchase", and they are "non-refundable unless required by
   law or your contract". Relevance AI's included plan Actions reset at each renewal and do not roll over, while
   bought top-ups do (per the Relevance AI page). opencode credit expiry: UNVERIFIED.
6. **Credits do not buy every feature.** ChatGPT: "Buying credits does not unlock Ultrafast on Pro 100".
7. **Rounding.** GitHub Actions minutes (used by the Copilot coding agent and code review): "GitHub rounds the minutes
   and partial minutes each job uses up to the nearest whole minute". Copilot Studio credit packs come in blocks of
   25,000, so 612,000 credits means 25 packs.
8. **Idle billing in disguise.** Copilot Studio bills each agent-flow trigger "at the same rate as one agent flow
   action, including failed polling-trigger evaluations that don't start a flow run". AgentKit vector-store storage
   accrues "$0.10 / GB per day" whether or not anyone queries it, and containers have a 5-minute minimum. Devin is the
   opposite: idle sessions sleep after 5 minutes and "do not consume usage" while sleeping.
9. **Surcharges on top of the model's list price.** Grok Build (Cursor) adds a "Grok Build Token Rate" of $0.25 per 1M
   tokens on third-party usage on Teams, even with your own key (BYOK). opencode Zen adds a card fee of "4.6% +
   $0.31" per top-up. On Grok Build, third-party model tokens are billed from the first request on top of the seat
   price, because the seat does not include them (per the Cursor page).
10. **What happens at the cap.** Copilot Business/Enterprise: if admins don't allow paid usage, "Copilot pauses until the
    next cycle". Devin: "sessions pause until your allowance refreshes or you purchase more credits". Copilot Studio:
    with no credits it "blocks new agent flow runs. It doesn't block the agent that calls the flow". opencode Go Teams
    starts with Extra Usage ON, which means pay-as-you-go instead of a stop.
11. **Plans that end themselves.** GitHub Copilot: annual Pro/Pro+ plans kept on legacy premium requests after the
    June 1, 2026 switch are "automatically downgraded to Copilot Free" when they end. Users who subscribed through
    GitHub Mobile "can't buy additional AI credits through GitHub Mobile".
12. **Licence thresholds.** Open WebUI is free, but its licence branding clause applies above 50 end users in a rolling
    30 days. Above that you need an enterprise licence (contact sales) ([Open WebUI](../products/open-webui.md)).
13. **Feature gates that force an upgrade.** Custom GPT creation is "not available on personal ChatGPT accounts, including
    Free, Go, Plus, and" Pro. Cursor/Grok "Plus isn't available for teams". SSO, SCIM, audit logs and "No model
    training on your content by default" start at Team/Business tiers (Claude, ChatGPT). ZDR is not named on any
    consumer pricing page we read, except LM Studio Pro's "Included usage for GPT Sol 6.1 and Claude Opus 5.5 (ZDR)".
14. **Fast-moving prices.** In the last 12 months: Claude Team Standard went from $25 to $20 (annual), and Premium
    from $150 to $100. Windsurf Pro went from $15 to $20 between 2026-03-08 and 2026-05-27. Devin's ACU self-serve plans
    ended between 2026-03-22 and 2026-06-08. Devin Teams dropped its $40 seat fee after 2026-09-17. GitHub moved from
    premium requests to AI credits on 2026-06-01. OpenAI's Agent Builder was retired on 2026-11-30. Cursor's pricing URL
    now 308-redirects to grok.com. Sources (Wayback URLs) are on each product page.
15. **Formats (L2) have a running cost.** Each installed Agent Skill loads ~100 metadata tokens into every session (50
    skills ≈ 5,000 input tokens, CALCULATED). Claude's docs advise "under 200 lines per CLAUDE.md file. Longer files
    consume more context and reduce adherence." At R, 5,000 extra input tokens x 6,000 S3 sessions = 30M tokens = $60 a month.
