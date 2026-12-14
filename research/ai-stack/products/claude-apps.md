---
title: Claude apps
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (download page and Help Center live 2026-12-08, https://claude.com/download)
vendor: Anthropic
---
# Claude apps
The Claude apps are Anthropic's own chat and work assistant for end users: the claude.ai website, desktop apps (macOS, Windows, Linux beta) and mobile apps, plus a Chrome extension. Anthropic runs the service and the apps only talk to Anthropic models. They are not the Claude models themselves ([Claude models](claude-models.md), L9) nor the developer API ([Anthropic API](anthropic-api.md), L7), and not the terminal agent [Claude Code](claude-code.md), although Claude Code also runs inside the desktop app.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: [Anthropic API](anthropic-api.md) / [Claude models](claude-models.md) (inferred, not stated on the pages read)
- Surface kinds: web chat, desktop app, mobile app, browser extension, (Claude Code pane in desktop). Voice: unconfirmed.
- Models: fixed vendor (Anthropic only, per the download page)
- Extensibility: connectors (incl. custom), desktop extensions, [Agent Skills](agent-skills.md) (page not read), [MCP](mcp.md) (not named on pages read)
- Alternatives (same layer): [ChatGPT](chatgpt.md), [Gemini app](gemini-app.md), [Perplexity](perplexity.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Web app | claude.ai, login and chat | VERIFIED | https://claude.com/download (claude.ai/download redirects 301), 2026-12-08 |
| Desktop apps | macOS (universal), Windows (x64, arm64, Microsoft Store), Linux beta (Ubuntu/Debian) | VERIFIED | https://claude.com/download, 2026-12-08 |
| Mobile app | iOS app confirmed; Android not confirmed in fetched text | VERIFIED (iOS) / UNVERIFIED (Android) | https://claude.com/download, 2026-12-08 |
| Browser extension | "Claude in Chrome" via Chrome Web Store; also a connector usable from desktop | VERIFIED | https://support.claude.com/en/collections/18031491-claude-in-chrome , 2026-12-08 |
| Connectors | Web connectors (e.g. Google Drive, Slack) on web, desktop, mobile; desktop extensions for local files and apps; collection has pre-built and custom groups | VERIFIED | https://support.claude.com/en/collections/15399129-connectors , 2026-12-08 |
| Sync | Conversations, projects, memory, preferences sync across devices | VERIFIED | https://claude.com/download (FAQ), 2026-12-08 |
| Claude Code in app | "Claude Code runs directly in the desktop app"; CLI sessions movable with `/desktop` | VERIFIED | https://claude.com/download, 2026-12-08 |
| Agent features | Cowork (hands tasks from mobile to desktop), Claude Code environments (desktop, terminal, VS Code, JetBrains, Slack, web); Duet research preview with waitlist | VERIFIED (listing only) | https://claude.com/download ; https://support.claude.com/en/collections/14445694-claude-code , 2026-12-08 |
| Projects | Project instructions and knowledge files; a new beta Projects version rolling out on Pro/Max/Ultra | VERIFIED | https://support.claude.com/en/articles/9517075-what-are-projects (2026-12-08; see [Custom GPTs, Gems and Claude Projects](custom-gpts-and-gems.md)) |
| Skills | Claude.ai accepts uploaded skills with only the six spec frontmatter keys; listed as a client on agentskills.io | SECONDARY (summarised docs tail) / MARKETING (showcase) | https://code.claude.com/docs/en/skills ; https://agentskills.io/home (2026-12-08) |
| Models | Download page lists only Anthropic models (Opus, Sonnet, Haiku, others) | VERIFIED | https://claude.com/download, 2026-12-08 |

## Limits and gotchas
- Voice mode, Android and MCP articles were not reached; their detail is UNVERIFIED here (not "unsupported"). Projects and Skills rows rely on the pages named in the table.
- Linux desktop is beta and limited to Ubuntu/Debian.
- Product names (Cowork, Duet) come from the vendor's own listing only; no technical docs read.

## Run it locally?
No. It is a hosted service; the desktop app is a client. Local-only use is not offered by Anthropic's apps; for local models use an L8 server plus another client.

## Pricing
Checked 2026-12-08 · pricing page: https://claude.com/pricing
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Pro seat | one individual's access, with a usage allowance (not a message count) | "$17 Per month with annual subscription discount ($200 billed up front). $20 if billed monthly." | annual $200 up front vs $20 x 12 = $240 monthly (CALCULATED: 17% less); one user | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Max seat | individual access with "5x Pro usage every 5 hours and every week" | "$100 Per month" ("Both plans are billed monthly") | monthly only | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Ultra seat | individual access with "10x Pro usage every week", "No 5-hour limit" for verified accounts | "$200 Per month" | monthly only | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Team Standard seat | org member; "All Claude features, plus more usage than Pro" | "$20 Per seat / month if billed annually. $25 if billed monthly." | "For teams of 2 to 150" | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Team Premium seat | org member with "5x more usage than standard seats" | "$100 Per seat / month if billed annually. $125 if billed monthly." | seat types can be mixed ("Mix and match seat types") | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Enterprise seat + usage | seat fee plus tokens used | "US$20/seat/month + tax, billed annually, 20 seat minimum. Usage cost scales with model and task." and "usage billed at API rates" | annual billing only; volume discounts via sales ("We don't publish discount rates") | VERIFIED | https://claude.com/pricing, 2026-12-08 |
| Usage credits (extra usage) | tokens used after the plan allowance is hit | "turn on usage credits to keep working at standard API rates" (paid plans only) | per-token API rates, see [Anthropic API](anthropic-api.md) | VERIFIED | https://claude.com/pricing (FAQ), 2026-12-08 |
| Usage window (5-hour session, weekly) | the allowance: compute use across chat, Claude Code, all surfaces; "no fixed message count" | included in seat price | rolling five-hour window plus weekly cap | VERIFIED | https://claude.com/pricing (FAQ), 2026-12-08 |

**Modifiers:** Model choice changes how fast the allowance drains ("How fast you reach a limit depends on the model you use, how long your chats are, and how large your files are"). Fable: on Pro "paid with usage credits"; on Max and Ultra "up to half your weekly limit" ("50% of weekly limits*"). Opus: not on Free. Batch, cache and region modifiers: none found (token rates apply only to credits/API). Enterprise "Network-level access control", "IP allowlisting" are admin features, not price modifiers.
**Free tier and credits:** Free $0, "Limited usage every 5 hours and every week". Max includes "$100 a month in API credits to build on the Claude Platform"; Ultra "$200 a month in API credits"; Team "Up to $500 per month in pooled API credits". Per https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan the monthly API credits "can't be used in Claude Code or the Claude apps, including for usage credits". Expiry: not stated on pages read (UNVERIFIED).
**Tier gates:** Claude Code, Projects, Claude in Chrome, Microsoft 365, Sheets/Whiteboards (beta), Science, hand-off/scheduled tasks: "No" on Free, "Yes" on Pro and up. Opus: No on Free. Team adds central billing, SSO, "No model training on your content by default", connector admin controls, enterprise search. "Project sharing and collaboration": listed "No" on all individual plans. Enterprise adds spend limits, role-based access, SCIM, audit logs, Compliance API, custom data retention, network access control, IP allowlisting, "HIPAA-ready offering available". Priority access at high traffic: Max and up. ZDR: not named on the page (UNVERIFIED).
**Limits that act like prices:** The 5-hour and weekly windows are the real price. Free < Pro ("at least 5x more usage per 5-hour session than Free") < Max (5x Pro) < Ultra (10x Pro weekly). "we may limit your usage in other ways, such as weekly and monthly caps or model and feature usage, at our discretion". At the cap: wait for reset, upgrade, or turn on usage credits (pay-as-you-go at API rates). Claude Code shares the same pool as the apps.
**Idle / hidden costs:** An `ANTHROPIC_API_KEY` set in the environment makes Claude Code bill the API instead of the subscription (support.claude.com article above). Price shown excludes tax. Enterprise has a 20-seat minimum and annual commitment. No idle fee for seats found.
**Price history (last 12 months):** 
| date | change | source |
|---|---|---|
| 2025-12-09 snapshot vs 2026-12-08 | Team Standard $25 annual / $30 monthly, "Minimum 5 members" -> $20 / $25, teams of 2 to 150. Team Premium $150 annual -> $100 annual / $125 monthly. Max was sold as "Choose 5x or 20x more usage than Pro" (now Max 5x $100 and a separate Ultra $200 with 10x weekly). Pro $17/$20 unchanged. Enterprise now "$20/seat/month ... usage billed at API rates" (not on the Dec 2025 snapshot lines read). Intermediate changes: see the next rows. | http://web.archive.org/web/20251209003345/https://claude.com/pricing (VERIFIED-ARCHIVE) |
| between 2025-12-09 and 2026-03-09 | Team Premium seat $150 (annual) -> $100 annual / $125 monthly ("5x more usage than standard seats"); Team Standard $30 monthly -> $25 monthly (2026-03-09 text: "$25 if billed monthly"; the annual figure was cut off in the text read) | http://web.archive.org/web/20260309014545/https://claude.com/pricing (VERIFIED-ARCHIVE) |
| 2026-06-08 | Team Premium still $100 annual / $125 monthly; no change found vs 2026-03-09 | http://web.archive.org/web/20260608211126/https://claude.com/pricing (VERIFIED-ARCHIVE) |
| 2026-09-09 | Pro "$17 ... ($200 billed up front). $20 if billed monthly" (same as today); Team Standard "$20 Per seat / month if billed annually. $25 if billed monthly" and Premium $100 / $125 (same as today); Max still sold as "From $100" with "Choose 5x or 20x more usage than Pro" - so the Max/Ultra restructure (Max 5x $100 + Ultra $200) happened after 2026-09-09 (exact date not determinable) | http://web.archive.org/web/20260909053101/https://claude.com/pricing (VERIFIED-ARCHIVE) |

Scenarios (CALCULATED): S1 = included in plan allowance (Pro/Max/Team; no per-token charge unless usage credits are on); the page gives no tokens-per-window figure, so whether one session fits is UNVERIFIED. S2 = n/a as an app workload (needs API billing, see [Anthropic API](anthropic-api.md)). S3 = n/a (a 24/7 agent needs API billing; consumer seats are a rolling allowance). S4 (seats only) = 10 x $20 = $200/month, 10 x $20 x 12 = $2,400/year on Team Standard annual; 10 x $25 = $250/month if billed monthly; Premium 10 x $100 = $1,000/month. Whether 2M in + 200k out per person fits a Standard allowance: UNVERIFIED (no token figures published). The shared S3 agent is not an app workload (n/a).

## Sources
- https://claude.com/pricing (accessed 2026-12-08)
- https://support.claude.com/en/articles/11145838-using-claude-code-with-your-pro-or-max-plan (accessed 2026-12-08)
- http://web.archive.org/web/20251209003345/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260309014545/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260608211126/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- http://web.archive.org/web/20260909053101/https://claude.com/pricing (Wayback, accessed 2026-12-08)
- https://claude.com/download (accessed 2026-12-08)
- https://support.claude.com (accessed 2026-12-08)
- https://support.claude.com/en/collections/15399129-connectors (accessed 2026-12-08)
- https://support.claude.com/en/collections/18031491-claude-in-chrome (accessed 2026-12-08)
- https://support.claude.com/en/collections/14445694-claude-code (accessed 2026-12-08)
