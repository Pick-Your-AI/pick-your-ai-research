---
title: AnythingLLM
layer: L1
also_layers: [L8]
role: app
operated_by: hybrid
license: open-source (MIT)
maturity: GA (docs banner "v1.20.0 is live", no date; source https://docs.anythingllm.com/, accessed 2026-12-08)
vendor: mintplex-labs
---
# AnythingLLM

AnythingLLM, by Mintplex Labs Inc., is an all-in-one app for chatting with your documents (RAG workspaces) and running agents. It comes as a single-user **Desktop** app (Mac, Windows, Linux), a multi-user **Docker** server, and a hosted cloud instance (cloud docs not read). It is a front-end and orchestration app, not a general inference server: its optional built-in local engine is for its own use. Docs say the built-in engine is **Lemonade running llama.cpp** (GGUF), not Ollama. Because it ships that engine (default on Desktop), it also occupies L8, like LM Studio and Jan (area-lead decision under placement rule 1: a distinct shipped component).

## Where it sits
- Layer: [L1 Application](../layers/l1-application.md) (also [L8 Inference server](../layers/l8-inference-server.md) through the built-in Lemonade/llama.cpp engine)
- Runs on: built-in llama.cpp-based engine (default on Desktop, opt-in on Docker via `ENABLE_BUILT_IN_LLM=true`), or external providers incl. [Ollama](ollama.md), [LocalAI](localai.md), [LiteLLM](litellm.md), and cloud APIs
- Deploys to: desktop installer, Docker, cloud
- Speaks: [MCP](mcp.md); vector store default [LanceDB](lancedb.md), others supported
- Alternatives (same layer): [Open WebUI](open-webui.md), [LibreChat](librechat.md), [Jan](jan.md), [LM Studio](lm-studio.md)

## Capabilities
| capability | detail | evidence | source |
|---|---|---|---|
| Variants | Desktop: single-player, no public web UI. Docker: multi-user, permissions, white-labeling, embeddable widgets | VERIFIED | https://docs.anythingllm.com/installation-desktop/overview ; .../installation-docker/overview (2026-12-08) |
| Built-in engine | Lemonade + llama.cpp (GGUF); Ollama is not bundled | VERIFIED | https://docs.anythingllm.com/setup/llm-configuration/local/built-in (2026-12-08) |
| Providers | Dozens: OpenAI, Azure, Bedrock, Anthropic, Gemini, Mistral, Groq, OpenRouter, Ollama, LM Studio, LocalAI, LiteLLM and more | VERIFIED | https://github.com/Mintplex-Labs/anything-llm (2026-12-08) |
| RAG | Workspaces; default LanceDB vector DB and native embedder | VERIFIED | README; https://github.com/Mintplex-Labs/anything-llm/blob/master/docker/HOW_TO_USE_DOCKER.md (2026-12-08) |
| Agents | Built-in skills (RAG search, web browse/scrape, SQL, file system, Gmail, Calendar, Outlook, scheduled jobs); custom code skills (plugin.json + handler.js); no-code Agent Flows | VERIFIED | https://docs.anythingllm.com/agent-flows/overview ; desktop/docker overview (2026-12-08) |
| MCP | Config in `anythingllm_mcp_servers.json` or UI; transports stdio (default), sse, streamable; `forwardIdentity` option | VERIFIED | https://docs.anythingllm.com/mcp-compatibility/overview (2026-12-08) |
| License | MIT, "Copyright (c) Mintplex Labs Inc." | VERIFIED | https://raw.githubusercontent.com/Mintplex-Labs/anything-llm/master/LICENSE (2026-12-08) |
| Release | v1.20.0 per docs banner; date unknown | VERIFIED (version), date unknown | https://docs.anythingllm.com/ (2026-12-08) |

## Limits and gotchas
- Desktop is not multi-user and has no web UI; use Docker for teams.
- Older Desktop builds used a built-in Ollama-based engine; newer installs use Lemonade, so older guides differ.
- The cloud offering, vector DB and embedder pages were not read.
- Agent tool access (files, email, SQL) widens the blast radius; review skills before enabling.

## Run it locally?
Yes. The Desktop installer works offline with the built-in engine; or run the Docker image and connect it to a local Ollama or llama.cpp server.

## Pricing
Checked 2026-12-08 · pricing page: https://anythingllm.com/cloud

Software: Desktop app free ("Download AnythingLLM — Free"); source MIT (GitHub licence API reports `MIT` for Mintplex-Labs/anything-llm, 2026-12-08); "Self-host with Docker for free". Paid: hosted Cloud instances (flat monthly). The LLM itself is not included: "Just bring an LLM API Key" (bill moves to the model API, e.g. [OpenAI API](openai-api.md)) or run local models ([Ollama](ollama.md), [LM Studio](lm-studio.md)).

| meter (what is counted) | function it measures | rate | granularity / minimum | evidence | source |
|---|---|---|---|---|---|
| Cloud Basic instance | one private hosted instance (custom subdomain) | "$50 /monthly"; "Perfect for independent use or small teams" | per instance per month; no seat meter published | VERIFIED | https://anythingllm.com/cloud 2026-12-08 |
| Cloud Pro instance | one private hosted instance with "priority resources" | "$99 /monthly"; "Higher performance with priority resources. Built for teams that rely on AI daily."; "72-hour support SLA" | per instance per month | VERIFIED | https://anythingllm.com/cloud 2026-12-08 |
| Enterprise | on-prem deployment, custom SLA/integrations, SSO, RBAC | "Contact Us" / "Request Quote" | contact sales | VERIFIED | https://anythingllm.com/cloud 2026-12-08 |
| Desktop / Docker self-host | the software | $0 | n/a | VERIFIED | https://anythingllm.com/cloud 2026-12-08 |

**Modifiers:** none found (no annual discount, no usage metering shown). Annual price not published: UNVERIFIED.
**Free tier and credits:** Desktop app and Docker self-hosting free; no free Cloud trial shown.
**Tier gates:** SSO and RBAC only in Enterprise ("SSO, RBAC, and more"); on-premise deployment and custom SLA Enterprise only; Pro adds "72-hour support SLA"; white-labeling and admin control listed as Cloud App Features (not tier-split on the page).
**Limits that act like prices:** none published for Cloud today. The Dec-2025 page capped Basic at "Up to 3 team members" and "<100 documents" (see history); no cap is stated now — treat as unknown.
**Idle / hidden costs:** you pay for the LLM separately ("Just bring an LLM API Key") — no token meter on this page; flat fee runs whether used or not.
**Price history (last 12 months):** prices unchanged ($50 Basic / $99 Pro), but limits text changed. VERIFIED-ARCHIVE 2025-12-08 snapshot (http://web.archive.org/web/20251208110927/https://anythingllm.com/cloud): Basic "Perfect for independent use of AnythingLLM or teams of less than 5 users and <100 documents ... Included vector database ... Up to 3 team members"; today those caps/lines are not shown.

**Scenarios (CALCULATED):** S1-S3: desktop/self-host free; cost = model API tokens (see L7), or $0 with a local model; n/a as an AnythingLLM price. S4: hosted Cloud is per instance, not per seat: Basic $50/month or Pro $99/month for the whole team (10 users; seat cap today not stated; Dec-2025 Basic capped at 3 members, so Pro is the safer reading) + API tokens 10 × (2M in + 200k out) + one S3 agent at the provider's rates. Annual: n/a (not published).

## Sources
- https://anythingllm.com/cloud (2026-12-08)
- http://web.archive.org/web/20251208110927/https://anythingllm.com/cloud (archive, 2025-12-08)
- https://api.github.com/repos/Mintplex-Labs/anything-llm/license (2026-12-08)
- https://github.com/Mintplex-Labs/anything-llm (accessed 2026-12-08)
- https://raw.githubusercontent.com/Mintplex-Labs/anything-llm/master/LICENSE
- https://docs.anythingllm.com/setup/llm-configuration/local/built-in
- https://docs.anythingllm.com/mcp-compatibility/overview
- https://docs.anythingllm.com/agent-flows/overview
- https://docs.anythingllm.com/installation-docker/overview
