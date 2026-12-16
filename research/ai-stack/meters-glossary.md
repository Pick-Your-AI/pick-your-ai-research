---
title: Meters glossary (what AI vendors actually count)
---
# Meters glossary: what AI vendors actually count

A pricing page **sells features** ("agents", "memory", "search") but the invoice **meters functions**: tokens read,
seconds a sandbox ran, gigabytes held for a month. This page lists every distinct billing meter found in the
pricing pass of **2026-12-08** across the 220 product pages, says what each one really measures, and lists the
names vendors give the same meter. Rates and quotes are on the product pages ("## Pricing" section) and on the six
compare pages linked from the [Pricing hub](pricing.md). This page defines; it does not repeat prices
except as examples, and every example comes from a product page read on 2026-12-08.

How to use it: when a pricing page uses a word you cannot map to work done (a "credit", an "LSU", an "action"),
find it in the synonym column, read the definition, then ask the four questions at the end of each family.

## The ten families at a glance
| family | what is counted | typical layers |
|---|---|---|
| 1. Tokens | text units read or written by a model | L7, L9, behind L1 and L6 |
| 2. Time on compute | seconds or hours a machine, sandbox, container or session exists or works | L5, L6, L8, L14, L16 |
| 3. Requests and calls | one search, tool call, retrieval, gateway request | L5, L6, L7 |
| 4. Executions and steps | one workflow run, step, action, conversation | L3 clouds, L5, L6 |
| 5. Stored data | gigabytes (or vectors, events, traces) held per day or month | L5, L6, L7, L14 |
| 6. Data moved or processed | gigabytes ingested, scanned, sent out; pages; media minutes | L5, L7, L14 |
| 7. Seats and plans | a named person, an organisation, a flat plan with caps | L1, L3 clouds, L5, L13 |
| 8. Abstract units | credits, DBUs, LSUs: a vendor currency that hides the meter behind it | L1, L5, L6 |
| 9. Commitments and reservations | capacity you pay for whether used or not | L7, L14 |
| 10. Licences, royalties and purchases | a right to use, or a thing you buy once | L8-L16 |

A last section lists **limits that act like prices** (allowance windows, rate-limit tiers, caps, minimums): they
are not meters, but they decide the bill as surely as a rate does.

## 1. Tokens
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| Input token | One token of prompt sent to the model: system prompt, history, tool definitions, tool results, documents. Billed on every request, so a long conversation re-bills its history each turn unless cached. | Reading | "Input", "Base input tokens", "Input price", "CACHE MISS" input ([Claude API](products/anthropic-api.md), [OpenAI API](products/openai-api.md), [Gemini API](products/gemini-api.md), [DeepSeek](products/deepseek-models.md), every other L7 API, [Ollama](products/ollama.md) cloud) |
| Output token | One token generated. Includes reasoning ("thinking") tokens on the vendors that say so, even when you never see them. | Writing and reasoning | "Output", "Output price (including thinking tokens)" (all L7 APIs) |
| Cache-read token | An input token served from a prompt cache at a discount. Discount size differs by vendor and model; one vendor found bills cache reads at the full input rate ([Cerebras](products/cerebras-inference.md)). | Re-reading something the provider kept | "Cached input", "Cache hits and refreshes", "Context caching price", "(cached)", "CACHE HIT" (OpenAI, Anthropic, Gemini, [Vertex](products/vertex-ai.md), [Bedrock](products/amazon-bedrock.md), [Azure](products/azure-ai-foundry-models.md), [Fireworks](products/fireworks-ai.md), [Together](products/together-ai.md), [Mistral](products/mistral-api.md), DeepSeek, [Groq](products/groqcloud.md)) |
| Cache-write token | An input token written into the cache, billed above the normal input rate, with a price per lifetime. | Asking the provider to keep a prefix | "5m cache writes / 1h cache writes" (Anthropic), "Cache writes (30 min / 12 hr)" (OpenAI), Vertex cache write (announced for 2027-01-12) |
| Cache storage (token-hour) | Tokens held in an explicit cache, billed per hour held. | Keeping context warm | "$1.00 / 1,000,000 tokens per hour" (Gemini API explicit caching) |
| Tool-overhead token | Input tokens the provider adds when tools are enabled (tool-use system prompt, tool definitions, hidden tool instructions). Billed as input; not a separate line. | Describing tools to the model | "Tool use system prompt tokens" (Anthropic); Gemini: "internal tool system instructions and function declarations when using grounding" are billed |
| Definition tokens (L2) | Tokens an agent-definition file adds to every request: skill metadata, CLAUDE.md, plugin descriptions, MCP tool lists. | Carrying instructions | no vendor name; see [Agent Skills](products/agent-skills.md), [CLAUDE.md and rules files](products/claude-md-and-rules-files.md), [MCP](products/mcp.md), [Playwright MCP](products/playwright-mcp.md) |
| Fine-tuning token | Tokens processed in a training job, often with a per-job minimum. | Training | "Supervised Fine-Tuning" per 1M, "Serverless Training API" (Together, Fireworks) |
| Tokens repriced in a platform unit | The same tokens, billed in the platform's currency at the platform's rate, which can differ from the model vendor's list price. | Reading and writing, resold | "AI Credits per 1M tokens" ([Snowflake Cortex Agents](products/snowflake-cortex-agents.md)), "Model Serving DBU per 1M" ([Databricks](products/databricks-agent-bricks.md)), "GitHub AI Credits" converted from tokens ([GitHub Copilot](products/github-copilot.md)), "Credits" per 1M tokens ([OpenAI Codex](products/openai-codex.md)), "Copilot Credit" ([Copilot Studio](products/copilot-studio.md)) |
| Per-token surcharge | A fee per token on top of the model's price, charged by an app or gateway. | Routing | "Grok Build Token Rate" ([Grok Build, formerly Cursor](products/cursor.md)) |

**Modifiers that change a token's price** (the same token, a different rate):
| modifier | what triggers it | vendor names |
|---|---|---|
| Context band | The whole request is repriced when the prompt passes a length threshold. | "Short context (≤272K) / Long context (>272K)" (OpenAI, Azure); "prompts over 100,000 tokens" (Anthropic Haiku 5.5, also shown by [OpenRouter](products/openrouter.md)) |
| Service tier | You choose slower-and-cheaper or faster-and-dearer processing. | Batch, Flex, Priority, "Fast mode", Ultrafast, Spot, Scale (OpenAI, Anthropic, Gemini, Vertex, Bedrock, Azure, Fireworks, Groq, Mistral) |
| Region / residency uplift | You pin where inference runs. | "Regional processing (data residency) ... 10% uplift" (OpenAI); `inference_geo` 1.1x (Anthropic); Data Zone (Azure); Geo profile (Bedrock); regional endpoint (Vertex) |
| Privacy uplift | You ask for isolated processing. | "Private Inference incur a 40% uplift" (OpenAI) |
| Time of day | Peak and off-peak hours have different rates. | PEAK / OFF-PEAK (DeepSeek, Ollama cloud) |
| Gateway markup | A router adds a percentage when you buy credits or bring your own key. | credit-purchase and BYOK fees (OpenRouter; rates on its [pricing page](https://openrouter.ai/pricing)); "Unified Billing" 5% ([Cloudflare AI Gateway](products/cloudflare-ai-gateway.md)); "4.6% + $0.31" per top-up ([opencode](products/opencode.md) Zen) |

Ask: are thinking tokens billed as output? is the cache read discounted, and is there a write fee? does a length
threshold reprice the whole request? does my region or tier choice multiply everything?

## 2. Time on compute
The same word ("hour") hides three different clocks. **Allocated time**: billed while the resource exists, busy or
not. **Active time**: billed only while the CPU works; waiting on a model or a tool is free. **Status time**:
billed while the vendor's state machine says "running".

| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| vCPU-second / vCPU-hour, active | CPU time actually consumed by the agent's process; drops to zero during I/O wait. | Agent code executing | "Runtime microVMs v2 CPU" ([Bedrock AgentCore](products/bedrock-agentcore.md)); "Harness Runtime CPU" ([DigitalOcean Managed Agents](products/digitalocean-managed-agents.md)) |
| vCPU-hour, allocated | vCPU reserved for the agent or sandbox for as long as the session or replica exists. | Holding capacity | "Hosted agents vCPU (hour)" ([Foundry Agent Service](products/azure-ai-foundry-agent-service.md)); "Agent Compute" ([Gemini Enterprise Agent Runtime](products/gemini-enterprise-agent-runtime.md)); LSU "Runtime vCPU" ([LangSmith Deployment](products/langgraph-platform.md)); "vCPU-second" ([E2B](products/e2b.md)); "vCPU-h" ([Daytona](products/daytona.md)); "1 vCPU Compute / second" ([Inngest](products/inngest.md) sandboxes); "CPU" per core / sec ([Modal](products/modal.md)) |
| GB-second / GB-hour of memory | Memory allocated (or peak used) over time. Usually keeps billing while the CPU meter is at zero. | Holding state in RAM | "Runtime v2 Memory", "Agent Memory", "Memory (GiB-hour)", "Harness Runtime memory", "GiB-second" (E2B), "GiB-h" (Daytona), "Memory" per GiB / sec (Modal), "GB-s" duration at a fixed 128 MB ([Cloudflare Agents](products/cloudflare-agents.md) on Durable Objects) |
| Session-hour | Wall-clock time a managed agent session is in the "running" state, whatever CPU it uses. Idle (waiting for the user) is not counted; waiting for the model is. | An agent loop being in progress | "Session runtime" ([Claude Managed Agents](products/claude-managed-agents.md)) |
| Container session | A fixed block of sandbox time, billed per block or per minute with a minimum. | A code-execution sandbox existing | "per 20-minute session per container", 5-minute minimum ([OpenAI Agents API](products/openai-agents-api.md), [Responses API](products/openai-responses-api.md), [AgentKit](products/openai-agentkit.md)); "container hour" / "per hour, per container" (Claude code execution); "Code Interpreter" per session (Foundry Agent Service); "per session (60 minutes)" (Together) |
| Sandbox running-hour by size | An hour of a sandbox of a named size. | Sandbox existing | "Cloud sandbox runtime" ([Letta Cloud](products/letta-cloud.md)); "FC Agent Sandbox" active vs hibernation ([Alibaba Cloud AgentRun](products/alibaba-cloud-agentrun.md)) |
| Tool CPU-second | CPU seconds used by tools the platform runs for you. | Server-side tool execution | "CPU time" (Letta Cloud) |
| Browser time | Time a hosted browser is open. | A headless browser existing | "browser hour" ([Browserbase](products/browserbase.md), billed per ms; [Browser Use](products/browser-use.md), per minute); "browser minute" ([Firecrawl](products/firecrawl.md)); "Browser Tool" vCPU-hour + GB-hour (AgentCore) |
| Agent-session minute (voice) | Minutes a voice agent is connected to a room. | A realtime agent being present | "agent session minutes" ([LiveKit Agents](products/livekit-agents.md)); "active agent minute" / "reserved minute" ([Pipecat](products/pipecat.md) Cloud); "WebRTC participant minutes" |
| Task compute-second | Seconds of a background task on a machine size, plus a per-run fee. | Background job running | "compute seconds" + "invocation" ([Trigger.dev](products/trigger-dev.md)) |
| Runner minute | CI minutes, rounded up per job. | A cloud coding agent's build machine | "GitHub Actions minutes" ([GitHub Copilot coding agent](products/github-copilot-coding-agent.md)) |
| Agent compute unit | A vendor's bundle of VM time, model use and tooling for a coding agent. | Agent work, undisclosed mix | "ACU" ([Devin](products/devin.md), [Devin Desktop](products/windsurf.md); Enterprise only now) |
| Deployment uptime | Hours a deployment (runtime plus its database) exists, used or not. | Being deployed | "Dedicated" deployment minimum (LangSmith Deployment); "Databricks Apps" DBU-hours; "AI Search unit"-hours (Databricks) |
| GPU instance-hour | An hour of a whole GPU machine (per-second or per-minute billing, sometimes a minimum). | Renting a machine | "On-Demand", "VM hour", "Price/GPU/hr" ([Amazon EC2](products/aws-ec2.md), [Compute Engine](products/google-compute-engine.md), [Azure VMs](products/azure-vms.md), [CoreWeave](products/coreweave.md), [Lambda Cloud](products/lambda-cloud.md)); Pod price per hr, Secure vs Community Cloud ([RunPod](products/runpod.md)) |
| Node-hour | An hour of a multi-GPU node; the smallest shape is the real minimum. | Renting 8 GPUs or a rack | "On-Demand Price ... / Hour" for an 8-GPU node (CoreWeave); see [H100](products/nvidia-h100.md), [Blackwell](products/nvidia-blackwell.md) |
| GPU-second (serverless) | A second of GPU while your container runs, including cold start and the keep-alive tail. | Inference or batch on demand | "GPU Tasks" per sec (Modal); Serverless worker per second (RunPod); "per GPU-second" / "per GPU-hour" dedicated deployments (Fireworks, Together); Endpoints hourly price ([Hugging Face](products/hugging-face-hub.md), [TGI](products/tgi.md)); "AC /hr" Anyscale credits ([Ray Serve](products/ray-serve.md)) |
| Chip-hour | An hour of one cloud-only accelerator. | Renting a TPU or Trainium | "per chip-hour" ([Google TPU](products/google-tpu.md)); instance-hour with a fixed chip count ([AWS Trainium](products/aws-trainium.md)) |
| Spot / preemptible hour | The same machine at a floating or discounted rate, revocable. | Renting spare capacity | Spot, Spot VM, preemptible (EC2, Compute Engine, Azure VMs, CoreWeave) |
| Control-plane cluster-hour | An hour of a managed Kubernetes control plane, with zero nodes or many. | Having a cluster | EKS cluster per hour, GKE cluster management fee, AKS tiers ([Kubernetes](products/kubernetes.md)) |
| Public IP address-hour | An hour of holding a public IPv4 address, attached or not. | Being reachable | "public IPv4 address" (EC2, CoreWeave) |
| Warehouse credit-hour | An hour of a data-warehouse engine, with a minimum per start. | Running SQL for an agent tool | Virtual warehouse, 60 s minimum (Snowflake Cortex Agents) |
| Standby minute | A minute an open realtime session waits. | Keeping a voice session open | GPT-Live standby (OpenAI API) |

Ask: which clock is it (allocated, active, status)? what is the minimum unit and the rounding? what keeps billing
when the agent waits, is paused, or is stopped? how long is the keep-alive tail after the last request?

## 3. Requests and calls
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| Search request | One web search, usually priced per 1,000. Results come back as input tokens, billed again by the model. | Looking something up | "Web search" per 1k tool calls (OpenAI); "per 1,000 searches" (Anthropic); "Web Search on AgentCore", "Web Answer"; "Web Search / Custom Search" (Foundry); "requests" ([Exa](products/exa.md), [Brave Search API](products/brave-search-api.md)); credits per search ([Tavily](products/tavily.md)); "Pro Search" limits ([Perplexity](products/perplexity.md)) |
| Grounding request | One model request that used the vendor's search or map index. | Looking something up inside the model call | "Grounding with Google Search / Maps / your data" (Gemini API, Vertex) |
| Result above a threshold | Each search result beyond the included number. | Wider retrieval | "each result above 10" (Exa) |
| Tool invocation | One call routed through a managed tool gateway, per 1,000. | Calling a tool | "Gateway API Invocations" / "InvokeTool" (AgentCore); "Action Gateway" (DigitalOcean); "Cortex Tools" (Snowflake); Agent Gateway calls converted to vCPU-hours (Gemini Enterprise Agent Runtime); "tool call", "trigger event" ([Composio](products/composio.md)); "Action" ([Relevance AI](products/relevance-ai.md)) |
| Retrieval call | One query against a hosted knowledge base or file index. | Fetching passages | "File search Tool call" (OpenAI); Managed KB "Retrieve" / "Agentic Retrieve" ([Bedrock Agents](products/bedrock-agents.md)); "read unit (RU)" ([Pinecone](products/pinecone.md)); "retrieval request" ([Mem0](products/mem0.md)) |
| Write call | One insert or update into a store. | Indexing, remembering | "write unit (WU)" (Pinecone); "add request" (Mem0); "Episode" ([Zep](products/zep.md)) |
| Credential request | One token or API-key fetch from a managed identity service. | Authenticating a tool call | "Identity" token or API key requests (AgentCore) |
| Policy evaluation | One authorisation check on a tool call. | Guarding a tool call | "Policy" per request (AgentCore) |
| Gateway request | One request passing through a model gateway (logged, cached or routed). | Proxying | "Requests per Month" + overage per 100K ([Portkey](products/portkey.md)); add-ons "per 1,000 requests" for ZDR, allowlists, BYOK ([Vercel AI Gateway](products/vercel-ai-sdk.md)) |
| Model request per day | A daily count of calls regardless of size. | Using a free or seat-bound CLI | "maximum model requests / user / day" ([Gemini CLI](products/gemini-cli.md)) |
| Transaction (character-based) | A unit of text processed, defined in characters, per 10,000. | Agent turns and ingestion | "OCI Generative AI Agents" transactions, "Data Ingestion" ([OCI Generative AI Agents](products/oci-generative-ai-agents.md)) |
| Text unit | 1,000 characters checked by a guardrail. | Filtering | "Text unit (1,000 characters)" (Bedrock Guardrails) |
| Payment transaction | A percentage plus a fixed fee per completed purchase. | Checking out | "% + $0.30 per successful transaction" ([Agentic Commerce Protocol](products/agentic-commerce-protocol.md) via Stripe) |

Ask: is a failed or empty call billed? do results come back as billable tokens too? is the free monthly quota
per account or shared across the organisation?

## 4. Executions and steps
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| Workflow run | One whole run of a workflow, however many steps. | Finishing a job | "workflow execution" ([n8n](products/n8n.md), [CrewAI AMP](products/crewai-amp.md)); "prediction" ([Flowise](products/flowise.md)) |
| Step-level execution | Each step, activity, timer or signal inside a run. One agent session can be dozens. | Durable progress | "execution" (run plus each step, Inngest); "durable action" ([Restate](products/restate.md)); "Action" ([Temporal](products/temporal.md)); flow node transitions (Bedrock Flows); agent-flow actions and triggers (Copilot Studio) |
| Per-action credit charge | A fixed number of credits each time an agent takes an action. | An agent doing one thing | "Flex Credits" (20 per action, [Agentforce](products/agentforce.md)); "Action" (Relevance AI) |
| Conversation / resolution | One conversation or resolved case, whatever it took inside. | An outcome | "Conversations", "Help Agent Resolutions" (Agentforce); "assist" ([ServiceNow AI Agents](products/servicenow-ai-agents.md)) |
| Message | One user or agent message, capped per plan. | A turn | "messages" with MAU caps ([watsonx Orchestrate](products/watsonx-orchestrate.md)); "message credits" ([Dify](products/dify.md)) |
| Task | One delegated coding task, limited per day and by concurrency. | A unit of delegated work | "Daily Tasks", "Concurrent Tasks" ([Google Jules](products/google-jules.md)) |
| Evaluation | One score, probe or eval run. | Judging output | "scores" ([Braintrust](products/braintrust.md)); "probe" ([promptfoo](products/promptfoo.md)) |

Ask: what exactly counts as one (the run, or each step)? are retries, polling triggers and failed runs counted?
is there an overage price, or a hard cap that forces the next plan?

## 5. Stored data
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| GB-month / GB-day of files or vectors | Data held in a vendor store, billed whether queried or not. Note the unit: per day is about 30 times per month. | Keeping knowledge | "File search Storage" per GB per day (OpenAI); "File Search Storage" (Foundry); "Cortex Search" indexed GB-month (Snowflake); "Knowledge Base Storage" GB-hour (OCI); Managed KB GB-month (Bedrock); "GB-month", "GiB-month" (Pinecone, [Chroma](products/chroma.md), [Zilliz/Milvus](products/milvus.md), [Weaviate](products/weaviate.md), Cloudflare); "100 credits/GB/day" ([LlamaCloud](products/llamaindex.md)); "Agent Storage" (Gemini Enterprise Agent Runtime) |
| Vector dimensions stored | Number of vectors times their dimension. | Index size | "vector dimensions" (Weaviate) |
| Memory event / record | Each event written to agent memory (with minimum and maximum billable sizes) and each long-term record kept per month. | Remembering | "Short-Term / Long-Term Memory" (AgentCore); "Memory Bank", "Sessions" operations as vCPU-hours (Gemini Enterprise Agent Runtime) |
| Workflow history GB-hour | Size of the event history of open and closed workflows over time; open ones cost far more. | Being resumable | "Active Storage GBh", "Retained Storage GBh" (Temporal) |
| Session / checkpoint storage | State of a paused agent session. | Being resumable | session storage GiB-month (DigitalOcean); paused-sandbox storage (E2B, Daytona) |
| Block / volume GB-month | Disks attached to a machine; keep billing when the machine is stopped. | Keeping a disk | gp3, pd-balanced, managed disk, "volume disk", "network volume", "filesystem", "Volumes" (EC2, Compute Engine, Azure VMs, RunPod, Lambda, Modal, CoreWeave) |
| Repo storage TB-month | Model and dataset repositories above the free allowance. | Hosting weights | "per TB-month" public / private (Hugging Face Hub) |
| Trace / log retention | Traces or logs kept, by count, by GB, or by retention tier. | Being able to look back | "base trace" / "extended trace" ([LangSmith](products/langsmith.md)); logs stored, GB-month stored (Cloudflare AI Gateway) |

Ask: per day or per month? does it bill while nothing queries it? is there a minimum billable size per item?

## 6. Data moved or processed
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| Tracing volume | Spans, observations or events ingested by an observability backend. One agent session is tens of units. | Watching the agent | "billable unit" = trace + observation + score ([Langfuse](products/langfuse.md)); "spans" ([Arize](products/arize-phoenix.md)); "processed data GB" (Braintrust); "telemetry records" ([Pydantic Logfire](products/pydantic-ai.md)); "observability events" ([Mastra](products/mastra.md)); "observability entries" (LiveKit); "span data GB" (Inngest); GB ingested (CloudWatch behind AgentCore) |
| Data scanned | Bytes a query touched. | Searching | "TiB queried" (Chroma) |
| Page | One page scraped, parsed or exported. | Reading the web or a document | "page" (Firecrawl, LlamaCloud, Exa contents); per 1,000 pages (OCR on model APIs) |
| Proxy traffic | Gigabytes through a residential proxy. | Browsing undetected | "GB of proxies", "proxy GB" (Browserbase, Browser Use) |
| Internet egress | Gigabytes sent out of the cloud. | Delivering output | "Data Transfer Out", egress (EC2, Azure VMs, Compute Engine, Modal; free on RunPod, Lambda, CoreWeave) |
| Media unit | Minutes of audio, characters of speech, images, seconds of video. | Non-text input and output | per minute / per hour of audio, per 1M characters, per image or video (OpenAI, Gemini, Groq, Mistral, Together, DeepSeek) |

## 7. Seats and plans
| meter | definition | function it measures | vendor names for it (products) |
|---|---|---|---|
| Individual seat-month | One person, one month, with an allowance that is usually not published in tokens. | Access for a person | Plus, Pro, Max, Ultra, Go, AI Pro, Premium, Super ([ChatGPT](products/chatgpt.md), [Claude apps](products/claude-apps.md), [Claude Code](products/claude-code.md), [Gemini app](products/gemini-app.md), GitHub Copilot, Grok Build, [Grok](products/grok.md), Devin, Perplexity, [Le Chat](products/le-chat.md), [LM Studio](products/lm-studio.md), opencode Go) |
| Team seat-month with a minimum | The same, with a minimum seat count and often annual billing. | Access plus admin controls | Business seat, Team Standard / Premium seat, Enterprise seat, "granted seat" (ChatGPT, Claude, GitHub Copilot, [Microsoft 365 Copilot](products/microsoft-365-copilot.md), [Gemini Enterprise](products/gemini-enterprise.md), Perplexity, Le Chat); Plus seat (LangSmith); "seat", "user", "team member" ([Agno](products/agno.md), Inngest, Logfire, Flowise, Trigger.dev); per user per month (Hugging Face, Ollama Team, [Docker](products/docker.md)) |
| Flat team fee | One price for the team, credited to a shared usage pool. | Access for a group | Teams flat fee for up to 100 members (Devin, Devin Desktop) |
| Per-organisation or per-instance plan | A plan for the whole organisation or one hosted instance. | A workspace | Team plan (Relevance AI); Cloud Basic / Pro per instance ([AnythingLLM](products/anythingllm.md)); Essentials / Standard with MAU and message caps (watsonx Orchestrate) |
| Plan fee with included usage | A monthly fee that includes a dollar amount or quantity of usage. | Platform access | Starter / Team with monthly credits (Modal); Pro with included credit (E2B, Trigger.dev); "included inference credits" ([HF Inference Providers](products/hf-inference-providers.md), Ollama) |
| Support subscription | Per machine, per GPU or per named user per year. | Someone to call | Ubuntu Pro, RHEL ([Linux kernel](products/linux-kernel.md)); Intel Priority Support ([SYCL/oneAPI](products/sycl-oneapi.md)); Developer support as a percentage of usage (Temporal) |

Ask: what is the minimum seat count and term? what does the seat include, in units I can check? what happens at
the cap: stop, slow down, or bill overage?

## 8. Abstract units (a vendor currency)
A credit is not a meter. It is a currency that the vendor converts into one or more of the meters above at a rate
it can change without changing the headline price. Always look for the conversion table.

| unit | converts into | products |
|---|---|---|
| Credit pegged to money | "1 AI credit = $0.01 USD" from token use; "1,000 credits = $1"; "LSU" where 1 LSU = $1.00 | GitHub Copilot; Letta Cloud; LangSmith and LangSmith Deployment |
| Credit per operation | search, crawl, parse or memory operations at a table of credits each | "API credit" (Tavily), "credits" (Firecrawl, LlamaCloud), credits per Episode (Zep), "message credits" (Dify), "Computer credits" (Perplexity) |
| Credit per action | a fixed number per agent action | "Flex Credits" (Agentforce); "Copilot Credit" (Copilot Studio); "Action" and "Vendor Credit" (Relevance AI) |
| Platform consumption unit | compute, storage and tokens all expressed in one unit with a contract price | "DBU" (Databricks); "AI Credits" and platform credits (Snowflake); "vCU" / "CU-hour" (Zilliz); "Anyscale Credits"; "Temporal Credits" |
| Dollar credits | prepaid or included dollars that expire | usage credits (Claude apps and API), credits valid 12 months (ChatGPT Business), one-time or monthly free credits (E2B, Modal, Cerebras, OpenRouter credits) |
| Usage multiple | an allowance stated as a multiple of another plan | "5x Pro usage" (Claude Max); weekly pool "4x / 15x / 50x Plus" (Grok Build, Grok) |

Ask: what is one credit worth in tokens, seconds or calls today? do credits expire or roll over? can the
included credits be spent on the feature I need?

## 9. Commitments and reservations
| meter | definition | vendor names for it (products) |
|---|---|---|
| Provisioned model capacity | Model throughput reserved per hour for a term; billed every hour of the term. | "Provisioned Throughput" per model unit-hour, "Reserved Tier" (Bedrock); "PTU" hour (Azure); "GSU" hour (Vertex); "Reserved Throughput" (Together, Fireworks) |
| Committed baseline | A discounted rate for a base level of agent runtime you promise to use. | "committed baseline" (AgentCore); 1-year / Flexible Savings columns (Gemini Enterprise Agent Runtime) |
| Compute commitment | A 1- or 3-year promise in exchange for a lower hourly rate. | Savings Plan, Reserved Instance, Committed use discount (CUD), Reservation, "up to 60%" reserved capacity (EC2, Compute Engine, Azure VMs, CoreWeave, Google TPU) |
| Capacity reservation | A dated block of GPUs paid up front. | "Capacity Blocks" (EC2); "1-Click Clusters" (Lambda); "Instant Clusters", "Reserved Clusters" (RunPod) |
| Plan minimum | A monthly floor you pay even when usage is lower. | "minimum usage" (Pinecone Standard and Enterprise), Weaviate, Cloudflare Workers Paid, Temporal Business "Greater of $500/mo or 10% of Usage Spend" |
| Management fee | A fee on top of machines you already pay for. | "Runtime instances" management fee (AgentCore); NVIDIA AI Enterprise per GPU-hour on top of the instance ([NVIDIA NIM](products/nvidia-nim.md), [CUDA](products/cuda.md)) |

## 10. Licences, royalties and purchases
| meter | definition | products |
|---|---|---|
| Open-source licence (no meter) | Free to use; the cost is the machine and the people. | most of L3, L8, L10-L13 (Apache-2.0, MIT, BSD-3-Clause, GPL-2.0) |
| Source-available restriction | Free to read and self-host, with limits on reselling or multi-tenant hosting. | n8n, Dify; branding clause above 50 end users ([Open WebUI](products/open-webui.md)) |
| Free-of-charge proprietary licence | No fee, but use is tied to the vendor's hardware or platform. | CUDA, [cuDNN](products/cudnn.md), [TensorRT](products/tensorrt.md), [PTX](products/ptx.md), [SASS](products/sass.md) ("only for use in systems with NVIDIA GPUs"); [Core ML](products/core-ml.md), [Metal](products/metal.md) (Apple platforms) |
| Open-weight licence threshold | Free below a size limit (monthly active users, revenue) or outside named uses. | [Llama](products/llama-models.md), [Qwen](products/qwen.md), [Mistral models](products/mistral-models.md), [Gemma](products/gemma.md) |
| Per-GPU software subscription | A yearly or hourly fee per GPU for supported software. | NVIDIA AI Enterprise "$ / GPU" per year or per hour (NVIDIA NIM, CUDA) |
| Company-size threshold | Free below an employee and revenue limit, paid seats above. | Docker Desktop |
| Developer-programme membership | A yearly fee to distribute on a platform. | Apple Developer Program (Core ML, Metal) |
| Standards-body membership and conformance fee | A yearly fee by company size; a fee to use the trademark. | RISC-V International ([RISC-V](products/risc-v.md)); Khronos membership and "Adopter fee" ([SPIR-V](products/spir-v.md), [Vulkan](products/vulkan.md), [OpenCL](products/opencl.md)) |
| ISA / IP licence and per-chip royalty | An upfront licence plus a royalty per chip shipped; amounts mostly unpublished. | [Arm AArch64](products/arm64.md); cross-licence only for [x86-64](products/x86-64.md) |
| One-off unit purchase | A machine, card, kit or rack bought once; for data-centre accelerators there is no public list price. | [Apple silicon](products/apple-silicon.md), [DGX Spark](products/dgx-spark.md), [Intel Gaudi](products/intel-gaudi.md); no public price: H100, Blackwell, [Vera Rubin](products/nvidia-rubin.md), [AMD Instinct](products/amd-instinct.md) |
| Contract price per GB | Memory sold under supply contracts, not at a list price. | [HBM](products/hbm.md) |
| Electricity | Your own meter: watts times hours times your tariff. | every purchasable part on L16 |

## Limits that act like prices
These are not billed, but they set the bill: they decide when you must buy the next tier.

| limit | what it does | where found |
|---|---|---|
| Rolling usage window | A seat's use is capped per 5 hours, per week or per month; the cap is not published in tokens. | "5-hour limit", "weekly limit" (Claude apps, Claude Code, ChatGPT / Codex, opencode Go); weekly pools (Grok Build, Grok) |
| Fair-use clause | The vendor may reduce use at its discretion. | Claude, Microsoft 365 Copilot, Le Chat, Perplexity |
| Rate-limit tier unlocked by spend | Requests or tokens per minute rise only after you have paid or prepaid a set amount. | usage tiers and monthly spend caps (Anthropic, OpenAI, Gemini prepay tiers) |
| Hard cap without overage | Past the included quantity the service stops until you change plan. | CrewAI AMP Basic executions; watsonx Orchestrate messages; Mistral monthly spend cap (HTTP 402); Copilot Business when paid usage is off |
| Concurrency cap | Number of parallel sandboxes, GPUs or tasks per plan. | Modal GPU concurrency, Jules concurrent tasks, E2B and Browserbase plan limits, RunPod hourly spend limit |
| Smallest purchasable shape | The minimum unit is larger than the workload. | 8-GPU nodes (CoreWeave, EC2 p5.48xlarge); 20-seat Enterprise minimum (Claude); credit packs of 25,000 (Copilot Studio) |
| Feature gate | A needed control exists only on a higher plan. | SSO, SCIM, audit logs, no-training default, ZDR, private networking: see "Tier gates" on each product page |
| Platform lock-in | Software that is free only on one vendor's hardware. | CUDA and its libraries on NVIDIA GPUs; Core ML and Metal on Apple hardware |

## Words that mislead
- **"Hour"** can be allocated, active or status time (family 2). Two platforms with similar rates per vCPU-hour
  can differ several-fold on the same workload.
- **"Action"** is a step in Temporal, a tool run in Relevance AI, and a 20-credit unit in Agentforce.
- **"Execution"** is a whole workflow run in n8n and CrewAI AMP, but the run plus every step in Inngest.
- **"Session"** is a 20-minute container block (OpenAI), a running-status period (Claude Managed Agents), a voice
  connection (LiveKit) and a 60-minute sandbox (Together).
- **"Credit"** is money in some products and an operation count in others (family 8).
- **"Memory"** is RAM (GB-hours) in a runtime price list and stored facts (events, records) in an agent-memory
  price list. AgentCore and Gemini Enterprise Agent Runtime sell both under that word.
- **"Free"** often means free of charge under a licence that limits hardware, company size or user count
  (family 10).

## Sources
Each row summarises the "## Pricing" sections of the linked product pages (vendor pricing pages read 2026-12-08,
quoted there with URLs) and the meters lists in the six compare pages:
[L0-L2](compare/pricing-l0-l2.md) · [L3-L5](compare/pricing-l3-l5.md) ·
[L6](compare/pricing-l6.md) · [L7-L9](compare/pricing-l7-l9.md) ·
[L10-L14](compare/pricing-l10-l14.md) · [L15-L16](compare/pricing-l15-l16.md).
Back to the [Pricing hub](pricing.md).
