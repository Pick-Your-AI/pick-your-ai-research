---
title: Agentic Commerce Protocol
layer: L4
also_layers: []
role: protocol
operated_by: hybrid
license: open-source (Apache-2.0)
maturity: beta (README status badge, accessed 2026-12-08, https://github.com/agentic-commerce-protocol/agentic-commerce-protocol)
vendor: OpenAI and Stripe (founding maintainers)
---
# Agentic Commerce Protocol

The Agentic Commerce Protocol is an open specification for letting an AI agent complete a purchase on behalf of a
buyer at a business, using the business's existing commerce and payment stack. It is a set of HTTP APIs
(described in OpenAPI) and JSON Schemas for checkout and for passing a delegated payment token from the agent to
the merchant. The spec is maintained by OpenAI and Stripe. `operated_by: hybrid`: the spec itself is not
operated by anyone; OpenAI (inside ChatGPT) and Stripe run hosted implementations, and merchants implement the
checkout endpoints on their own servers.

**Not to be confused with** the [Agent Client Protocol](agent-client-protocol.md) (Zed; editor <->
coding agent) or IBM's Agent Communication Protocol (agent <-> agent, folded into [A2A](a2a.md)).
All three are abbreviated "ACP"; this wiki always uses the full name.

## Where it sits
- Layer: [L4 Protocols / interop](../layers/l4-protocols.md) (sub-kind: commerce / payment)
- Builds on: [OpenAPI](openapi.md) (the HTTP API is published as OpenAPI YAML); the 2026-04-17
  version adds MCP-related material per its changelog title ([MCP](mcp.md)).
- Implemented by: OpenAI (ChatGPT checkout, see OpenAI commerce docs), Stripe (agentic commerce docs).
- Related (same layer): Agent Payments Protocol (AP2, Google-led; Apache-2.0; samples built on A2A and ADK; no
  page yet).

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Connects | buyer's AI agent <-> business (merchant) <-> payment provider; agent is not merchant of record | VERIFIED | https://github.com/agentic-commerce-protocol/agentic-commerce-protocol (accessed 2026-12-08) |
| Spec versions | date-based; released 2025-09-29 (initial), 2025-12-12 (fulfillment), 2026-01-16 (capability negotiation), 2026-01-30 (extensions, discounts, payment handlers), 2026-04-17 (cart, feed, orders, authentication, MCP); latest stable listed = 2026-04-17 | VERIFIED | same README (accessed 2026-12-08) |
| Format | OpenAPI YAML (agentic checkout, delegate payment) + JSON Schema data models + RFC design docs | VERIFIED | same README (accessed 2026-12-08) |
| Transport | HTTP APIs (REST, per OpenAPI files); details beyond that not checked | VERIFIED (partial) | same README (accessed 2026-12-08) |
| Auth model | authentication added in 2026-04-17 version per README; mechanism not checked here | UNVERIFIED | same README (accessed 2026-12-08) |
| Governance | jointly governed by OpenAI and Stripe as founding maintainers; consensus-based; "neutral foundation stewardship as ecosystem matures" stated as future path; CLA required | VERIFIED | same README, docs/governance.md (accessed 2026-12-08) |
| Reference implementations | OpenAI (developers.openai.com/commerce) and Stripe (docs.stripe.com/agentic-commerce) | VERIFIED | same README (accessed 2026-12-08) |
| Licence | Apache-2.0 | VERIFIED | same README (accessed 2026-12-08) |

## Limits and gotchas
- Status is beta; older versions stay available but can be marked deprecated in the changelog.
- Not foundation-governed (as of 2026-12-08); two companies hold maintainer control.
- Competes and overlaps with AP2 (Google-led) and with payment features of other agent platforms; adoption
  beyond the two founders was not verified for this page.

## Run it locally?
The spec is documents; you can implement the merchant checkout endpoints on any server and test with the
examples in the repo. A working purchase flow needs a participating agent surface and a payment provider.

## Pricing
Checked 2026-12-08 · pricing page: none (open specification)
| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Specification and reference code | none - nothing metered | $0 - open specification, free (Apache-2.0) | n/a | VERIFIED | https://api.github.com/repos/agentic-commerce-protocol/agentic-commerce-protocol/license (2026-12-08) |
**Modifiers:** none.
**Free tier and credits:** n/a - free specification.
**Tier gates:** none.
**Limits that act like prices:** none from the spec.
**Idle / hidden costs:** the spec is free but a purchase still pays a payment processor. Stripe's public price list says "2.9% + $0.30 per successful transaction for domestic cards" (https://stripe.com/pricing, 2026-12-08), its ordinary card rate. Whether Stripe or OpenAI charges an extra agentic-checkout / merchant fee was NOT found on the Stripe agentic-commerce docs page or developers.openai.com/commerce loaded today: UNVERIFIED, do not assume zero.
**Price history (last 12 months):** no price (free specification); Wayback not checked (API unreachable, curl exit 7, 2026-12-08)

Scenarios S1-S4: n/a (free spec; model tokens billed at L7).

## Sources
- https://github.com/agentic-commerce-protocol/agentic-commerce-protocol (README, accessed 2026-12-08)
- https://agenticcommerce.dev (project site, not fetched)
- https://developers.openai.com/commerce/ (not fetched)
- https://docs.stripe.com/agentic-commerce (not fetched)
- https://github.com/google-agentic-commerce/AP2 (AP2 README, accessed 2026-12-08)
1. https://stripe.com/pricing (2026-12-08)
2. https://docs.stripe.com/agentic-commerce (2026-12-08) - no fee text found
3. https://developers.openai.com/commerce (2026-12-08) - no fee text found
4. https://api.github.com/repos/agentic-commerce-protocol/agentic-commerce-protocol/license (2026-12-08)
