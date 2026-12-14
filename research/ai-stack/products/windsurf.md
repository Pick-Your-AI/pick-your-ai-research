---
title: Devin Desktop (formerly Windsurf)
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (renamed "Devin Desktop" 2026-06-02; source https://docs.devin.ai/desktop/devin-desktop-faq.md, accessed 2026-12-08)
vendor: Cognition
---
# Windsurf

Windsurf was an AI coding IDE (a VS Code-derived editor with the Cascade agent) and is now called **Devin Desktop**: "On June 2, 2026, Windsurf is becoming Devin Desktop", part of unifying products under the Devin brand (Devin Cloud, Devin Desktop, Devin CLI, Devin Review) at Cognition. The slug stays `windsurf`. It is an app for developers; it is not an inference server and it does not run models locally. Cascade is now the legacy agent: new conversations start with "Devin Local".

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: hosted models (Cognition's SWE models plus third-party)
- Deploys to: desktop IDE, Devin CLI (shared harness), JetBrains plugin (maintenance mode)
- Speaks: [MCP](mcp.md), [AGENTS.md](agents-md.md), [ACP](agent-client-protocol.md) (recommended for JetBrains)
- Alternatives (same layer): [Cursor](cursor.md), [GitHub Copilot](github-copilot.md), [Cline](cline.md). Sibling Cognition product: [Devin](devin.md).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Ownership history | July 2025: OpenAI's ~$3B acquisition talks collapsed; Google hired the CEO and staff under a ~$2.4B licensing/compensation deal; Cognition announced a definitive agreement to acquire Windsurf (IP, product, brand, remaining team) on 2025-07-14 | SECONDARY | https://www.techcrunch.com/2025/07/14/cognition-maker-of-the-ai-coding-agent-devin-acquires-windsurf/ ; https://www.deeplearning.ai/the-batch/google-cognition-carve-up-windsurf-after-openais-failed-3b-acquisition-bid/ (2026-12-08) |
| Rename | Windsurf -> Devin Desktop, 2026-06-02; "Pricing is unchanged" | VERIFIED | https://docs.devin.ai/desktop/devin-desktop-faq.md (2026-12-08) |
| Agent | Cascade (legacy; Code/Chat modes, todo planning, workflows, checkpoints); Devin Local replaces it | VERIFIED | https://docs.devin.ai/desktop/cascade.md (2026-12-08) |
| Models | In-house SWE-2.1, SWE-2, SWE-1.x, plus third-party (e.g. Claude, GPT) | VERIFIED | https://docs.devin.ai/desktop/models.md (2026-12-08) |
| MCP | stdio, Streamable HTTP, SSE, OAuth; config `.devin/mcp_config.json`; approval before tool calls | VERIFIED | https://docs.devin.ai/desktop/devin-local/customizations.md (2026-12-08) |
| Rules | `AGENTS.md`, `.devin/rules/*.md` (always_on/glob/model_decision/manual); legacy `.windsurfrules` still read; skills in `.devin/skills/` | VERIFIED | same customizations page; FAQ (2026-12-08) |
| Editor base | "VS Code-derived" data directory; no extension marketplace install | VERIFIED | FAQ; https://docs.devin.ai/desktop/getting-started (2026-12-08) |
| Pricing | Free, Pro, Max, Teams, Enterprise; usage-based self-serve since Mar 2026 | VERIFIED | https://docs.devin.ai/desktop/accounts/usage.md (2026-12-08) |

## Limits and gotchas
- Old docs.windsurf.com URLs redirect to docs.devin.ai; third-party guides use the old names (Cascade, `.windsurf/rules`).
- The fetched docs do not state the owner in one sentence; the Cognition ownership rests on press coverage plus the Devin branding.
- No license/EULA page was found (UNVERIFIED); treat as proprietary.
- JetBrains plugin is in maintenance mode.

## Run it locally?
The editor is a local desktop app, but inference is hosted; no local-model mode was verified.

## Pricing
Checked 2026-12-08 · pricing page: https://windsurf.com/pricing, which now redirects to https://devin.ai/pricing (shared with [Devin](devin.md)). Quota docs: https://docs.devin.ai/desktop/accounts/quota.md

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Plan Free | Desktop use with "Limited model availability" | "$0"; "Unlimited inline edits", "Unlimited Tab completions" | 1 member | VERIFIED | https://devin.ai/pricing (2026-12-08) |
| Plan Pro | daily + weekly token quota shared by Devin sessions, CLI and Desktop | "$20 per month" ("Full model availability and cloud agents") | 1 member; monthly only | VERIFIED | https://docs.devin.ai/admin/billing/self-serve.md (2026-12-08) |
| Plan Max | larger weekly quota, no daily cap | "$200 per month" | 1 member | VERIFIED | same |
| Plan Teams | shared prepaid on-demand credits | "$80 per month" flat, "up to 100 members" | monthly | VERIFIED | https://devin.ai/pricing (2026-12-08) |
| Tokens per request (quota meter) | "how many tokens the model uses for each request. The cost per token varies by model." Replaced the old prompt-credit meter in March 2026 | quota size per plan not published | daily + weekly calendar reset | VERIFIED | https://docs.devin.ai/desktop/accounts/quota.md (2026-12-08) |
| Extra usage | tokens past quota | "billed at API list prices for the model you're using" | per token; "Quota limits never limit your extra usage" | VERIFIED | same |
| Legacy enterprise credits | one prompt credit per premium-model message | "$120 for 1000 pooled credits" | $160/month default auto-refill cap | VERIFIED | https://docs.devin.ai/desktop/accounts/usage.md (2026-12-08) |
| Enterprise (ACUs) | local agents: tokens converted to ACUs at per-token rates on the models page | contact sales | order form | VERIFIED (says contact sales) | same |

**Modifiers:** "Priority and speed configurations (e.g., SWE-1.5 Fast, fast Opus variants) will increase the cost"; models that are "free for your plan" do not count against quota ("depends on your plan and current promotions"); cache reuse: "requests to the same model leverage caching"; ChatGPT-plan linking for GPT models. No batch/region modifier found.
**Free tier and credits:** Free plan with light daily/weekly quota; no trials of paid plans; old add-on credits were converted to extra-usage dollars at $0.04/credit ("every 250 add-on credits ... $10"). Purchased extra usage does not expire.
**Tier gates:** Teams adds SAML/OIDC SSO, usage tiers; Enterprise adds SCIM, VPC deployment, budgets, Jira/Teams. Legacy "Windsurf Enterprise" plans still exist. Devin Bots from Max/Teams.
**Limits that act like prices:** Free: "Wait until your next daily or weekly reset". Paid: buy extra usage or wait. Premium-model rate limits exist separately (troubleshooting page, not quantified).
**Idle / hidden costs:** none for the local editor itself; cloud-agent (Devin Cloud) usage draws from the same quota/credits, and Windows sessions cost ~9% more; Teams-wide credit pool shared by Desktop, CLI and cloud sessions.
**Price history (last 12 months):** grandfathered: "existing Pro subscriber at $15/mo" and Teams "$30/seat/mo Developer seat" were the pre-March-2026 prices (VERIFIED, quota page, 2026-12-08); now Pro $20, Teams $80 flat, Max $200. Wayback snapshot 2025-12-06 exists (https://web.archive.org/web/20251206122336/https://windsurf.com/pricing) but the fetch failed in this run, so the old table was not read. Clerk price-apps-h2 read it later (VERIFIED-ARCHIVE): 2025-12-06 "Free $0/month 25 credits/mo", "Pro $15/month 500 c[redits]", "Teams $30/user/month 500 credits/user/mo"; same on 2026-03-08 (http://web.archive.org/web/20260308150831/https://windsurf.com/pricing); 2026-05-27 (http://web.archive.org/web/20260527105506/https://windsurf.com/pricing) "Pro $20/month", "Max $200/month", "Teams $40/user/month". So the credit-based plans ended between 2026-03-08 and 2026-05-27; Teams later became the flat $80 (see [Devin](devin.md) history). windsurf.com/pricing now resolves to https://devin.ai/pricing.

## Sources
- https://devin.ai/pricing (2026-12-08)
- https://docs.devin.ai/desktop/accounts/quota.md (2026-12-08)
- https://docs.devin.ai/desktop/accounts/usage.md (2026-12-08)
- https://docs.devin.ai/admin/billing/self-serve.md (2026-12-08)
- https://docs.devin.ai/desktop/devin-desktop-faq.md (accessed 2026-12-08)
- https://docs.devin.ai/desktop/models.md
- https://docs.devin.ai/desktop/devin-local/customizations.md
- https://docs.devin.ai/desktop/cascade.md
- https://www.techcrunch.com/2025/07/14/cognition-maker-of-the-ai-coding-agent-devin-acquires-windsurf/
