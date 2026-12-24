---
title: Microsoft 365 Copilot (and Microsoft Copilot app)
layer: L1
also_layers: []
role: app
operated_by: provider-managed
license: proprietary
maturity: GA (Learn pages updated 2026-11-20 to 2026-12-02, https://learn.microsoft.com/en-us/copilot/plan/copilot-overview)
vendor: Microsoft
---
# Microsoft 365 Copilot (and Microsoft Copilot app)
Microsoft 365 Copilot is Microsoft's assistant embedded in Word, Excel, PowerPoint, OneNote, Outlook, Teams and a standalone Copilot app, grounded in work data through Microsoft Graph for licensed users. Microsoft runs it. It is not the agent-building tool [Copilot Studio](copilot-studio.md) (L6) and not [GitHub Copilot](github-copilot.md) (developer tool). The consumer Microsoft Copilot app (personal Microsoft account) shares the brand; Microsoft's own docs say the Copilot app works with both work (Entra) and personal accounts, and that Enterprise Data Protection applies only to Entra sign-ins. The consumer app's own features were not verified.

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md)
- Runs on: Microsoft-hosted models plus Anthropic Claude as a Microsoft subprocessor (see below); underlying model names unknown
- Surface kinds: in-document panes in Office apps, Teams, web chat, desktop and mobile app, Edge sidebar
- Models: multi-vendor, router-selected ("Auto", "Quick response", "Think deeper")
- Agent loop: built in (agents, Cowork, Autopilot)
- Extensibility: declarative agents, Copilot Studio agents, plugins
- Alternatives (same layer): [ChatGPT](chatgpt.md), [Gemini app](gemini-app.md), [Claude apps](claude-apps.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Office apps | Word, Excel, PowerPoint, OneNote; Basic tier has fair-use limits, Premium grounds in Graph/Work IQ | VERIFIED | https://learn.microsoft.com/en-us/copilot/plan/copilot-overview , 2026-12-08 |
| Teams | Meeting summaries and action items; refreshed chat-centered design (Dec 1, 2026 notes) | VERIFIED | https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes , 2026-12-08 |
| Copilot app / Chat | Web, desktop, mobile; Copilot Chat in Edge, Outlook, Teams; renamed "Microsoft Copilot" and "Microsoft Copilot Chat"; URL moving to copilot.cloud.microsoft | VERIFIED | https://learn.microsoft.com/en-us/copilot/plan/copilot-overview , 2026-12-08 |
| Windows | No dedicated Copilot-on-Windows page found; only passing release-note mentions | UNVERIFIED | https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes , 2026-12-08 |
| Agents | Scoped versions of Copilot; declarative agents in Chat; Cowork, Code, Autopilot (Frontier, usage-billed) | VERIFIED | https://learn.microsoft.com/en-us/copilot/microsoft-365/ , 2026-12-08 |
| Anthropic models | Claude offered via subprocessor; on by default for most commercial customers except EU/EFTA/UK; outside EU Data Boundary; not in GCC High/DoD | VERIFIED | https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor , 2026-12-08 |
| OpenAI models | Not named in pages read; "Switch Model" exists without names | UNVERIFIED | https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes , 2026-12-08 |
| License tiers | Copilot Chat (no Graph), Basic, Premium add-on; usage-based billing for Cowork/Code/Autopilot | VERIFIED | https://learn.microsoft.com/en-us/copilot/plan/copilot-overview , 2026-12-08 |

## Limits and gotchas
- Names are in flux and used inconsistently across Learn pages.
- Several guessed Learn URLs returned 404; copilot.microsoft.com redirects to copilot.com (not followed) and the consumer about page 404ed, so consumer-app facts are UNVERIFIED.
- Model availability depends on tenant geography and admin settings.

## Run it locally?
No. Cloud service tied to a Microsoft tenant or account.

## Pricing
Checked 2026-12-08 · pricing page: https://www.microsoft.com/en-us/microsoft-365-copilot/pricing (the older /microsoft-365/copilot/pricing URL returned HTTP 403 to curl). The page shown is the small/medium-business view; the Enterprise per-user price was not on it - UNVERIFIED.

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Seat, Microsoft 365 Copilot Business | Copilot in Word/Excel/PowerPoint/Teams/Outlook, Work IQ, pre-built agents | "Originally starting from $21.00 now starting from $18.00" "user/month, paid yearly"; "Annual subscription-auto renews. Usage-based billing for select advanced AI features." Page banner: "save up to 15%" | per user; annual commitment | VERIFIED | microsoft.com/en-us/microsoft-365-copilot/pricing, 2026-12-08 |
| Seat, Copilot Business, monthly billing | same | the page lists "Monthly subscription-auto renews" SKUs; amounts shown on the page: $25.20 / $28.20 / $38.40 (not tied to a SKU name in my extraction; $25.20 = 1.2 x $21.00 CALCULATED, i.e. 20% monthly premium) - UNVERIFIED mapping | per user | UNVERIFIED | same |
| Bundle: Microsoft 365 Business Standard with Copilot | Business Standard + Copilot | "$23.50" "user/month, paid yearly" | per user | VERIFIED | same |
| Bundle: Microsoft 365 Business Premium with Copilot | Business Premium + Copilot | "$32.00" "user/month, paid yearly" | per user | VERIFIED | same |
| Seat, Enterprise (E3/E5 add-on) | same | not on fetched page | - | UNVERIFIED | - |
| Metered agent usage (Copilot Credits) | custom agents' use beyond what the seat covers | "Customers can use custom agents built by their organization on a metered basis." rates: see [Copilot Studio](copilot-studio.md) | per Copilot Credit | VERIFIED | same |

**Modifiers:** annual vs monthly commitment (above); promotional discount ("save up to 15%"). No batch/cache/region rate. An M365 Copilot licence is an add-on: "add a Microsoft 365 Copilot license to an existing subscription" (the base plan is a separate cost).
**Free tier and credits:** "Try for free for Microsoft 365 Copilot Business" (trial; length not read). Copilot Chat in Outlook and the Microsoft Copilot app is included without the add-on (page text: "Includes Copilot in Outlook and the Microsoft Copilot app" for the base plans).
**Tier gates:** the licence "unlock[s] additional capabilities, including Work IQ, Copilot in Teams and Microsoft 365 apps such as Word, Excel, and PowerPoint, access to Microsoft pre-built agents like Researcher, Analyst, and Facilitator, and the ability to use assistive custom agents at no additional cost"; "advanced analytics" for licensed organisations. Copilot Studio inside the licence: "build and use internal agents within Microsoft 365 using the Copilot Chat and Standard harness at no additional cost"; standalone Copilot Studio adds more.
**Limits that act like prices:** employee-facing agent usage is included "Usage is limited to fair usage limits. Microsoft reserves the right to update the limits" (Copilot Studio billing page); computer-use agents are "not included in the Microsoft Copilot USL".
**Idle / hidden costs:** you still pay the underlying Microsoft 365 plan; advanced agent features are billed per Copilot Credit (pack $200 per 25,000 or pay-as-you-go).
**Price history (last 12 months):** the page itself shows a price cut/promo on Copilot Business ("Originally starting from $21.00 now starting from $18.00"; VERIFIED, no date). Wayback comparison: not checked.

**Scenarios (CALCULATED):** S1-S3: included in the seat for in-app Copilot use; custom-agent/autonomous runs bill Copilot Credits (n/a as a token-metered product). S4: 10 x $18 = $180/month (annual commit, $2,160/year); with an existing plan only; fits: usage is allowance-free "fair usage", token quota not published.

## Sources
- https://www.microsoft.com/en-us/microsoft-365-copilot/pricing (2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-copilot-studio/requirements-messages-management (2026-12-08)
- https://learn.microsoft.com/en-us/copilot/microsoft-365/ (2026-12-08)
- https://learn.microsoft.com/en-us/copilot/plan/copilot-overview (2026-12-08)
- https://learn.microsoft.com/en-us/copilot/implement/connect-to-ai-subprocessor (2026-12-08)
- https://learn.microsoft.com/en-us/microsoft-365/copilot/release-notes (2026-12-08)
