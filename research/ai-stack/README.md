---
title: AI Stack
---
# The AI stack, from the end user down to silicon

This section maps the whole AI stack as it stood on **2026-12-08**: 17 layers, 220 product pages,
22 same-layer comparison pages and 14 vendor pages. Every product sits on the layer where its main
job is done, carries the same flavor tags, and cites a source and access date for each claim.
Method, evidence levels and who wrote what: [About this section](about.md).

## How to read it
- **Top to bottom.** L0 is what a person touches; L16 is the chip. Each layer runs on the layers below it.
  A request typed into a chat app passes through most of them.
- **One product, one primary layer.** `layer` is where the product's main job is done. `also_layers` lists other
  layers where it ships a distinct component (LM Studio is an L1 app that embeds an L8 engine; Modal is L14 compute
  with an L5 sandbox API).
- **Compare only within a layer.** "MCP vs LangGraph vs Bedrock" is not a comparison: one is a protocol (L4), one a
  framework (L3), one a model API (L7). They stack. The layer pages and the compare pages hold the real
  comparisons.
- **A vendor is a group of products.** Anthropic, Google or NVIDIA each appear on many layers. Their vendor pages
  list those products by layer; they are never a row in a product comparison.
- **Names repeat across layers.** "Claude", "Gemini", "Triton", "Bedrock", "Copilot" each name things on two to five
  layers. Titles and slugs say which one is meant; see "Names that mean several things" below.

## Pricing
Every product page has a "## Pricing" section (checked 2026-12-08): what is actually metered, which function the
meter measures, and every rule that changes the bill. Start at the [Pricing hub](pricing.md) (how to read
the sections, four worked scenarios priced on every layer, the biggest surprises). The
[Meters glossary](meters-glossary.md) defines every billing meter and the names vendors give it.
Per-layer pricing comparisons: [L0-L2 apps and seats](compare/pricing-l0-l2.md) ·
[L3-L5 frameworks and tools](compare/pricing-l3-l5.md) · [L6 managed agent platforms](compare/pricing-l6.md) ·
[L7-L9 model APIs, servers, model licences](compare/pricing-l7-l9.md) ·
[L10-L14 software licences and GPU clouds](compare/pricing-l10-l14.md) ·
[L15-L16 ISAs and hardware](compare/pricing-l15-l16.md).

## Flavor tags (on every product page)
| tag | values | what it tells you |
|---|---|---|
| `layer`, `also_layers` | L0-L16 | Where it sits. |
| `operated_by` | provider-managed, self-hosted, local, hybrid | Who runs it. Provider-managed: the vendor runs it and you call it. Self-hosted: you run it on your servers. Local: it runs on the user's own machine. Hybrid: open-source core plus a vendor cloud, or a spec implemented by both sides. |
| `role` | app, format, sdk-framework, protocol, supporting-service, managed-platform, model-api, inference-server, model, framework, library, runtime, os-infra, compute, hardware | What kind of thing it is. |
| `license` | open-source (licence named), open-weight, source-available, proprietary | Open-weight: weights are downloadable under some licence; that is not the same as open source. Source-available: code is readable but the licence is not an open-source one. |
| `maturity` | GA, beta, preview, deprecated, unknown (with date and source) | Status on the access date. |
| `vendor` | organisation or steward | Who owns or stewards it. |
| `l6_test` (L6 candidates only) | met, boundary, unresolved | Result of the managed-agent-platform test. |

Evidence on each claim: **VERIFIED** (read in a primary source), **SECONDARY** (news or blog), **MARKETING** (vendor
claim without a technical document), **UNVERIFIED** (source failed or not found; never read as "not supported").

## The layer tree
### [L0 End-user surface](layers/l0-end-user-surface.md)
Where a person meets the system: chat window, IDE pane, terminal, voice, messaging bot. Surface kinds only; products that own a surface are L1.

### [L1 Application / product](layers/l1-application.md)
Finished products a person uses: chat apps, coding agents, IDEs, personal agents.

**Pages (33):** [Aider](products/aider.md) · [AnythingLLM](products/anythingllm.md) · [Apple Intelligence](products/apple-intelligence.md) · [ChatGPT](products/chatgpt.md) · [Claude apps](products/claude-apps.md) · [Claude Code](products/claude-code.md) · [Cline](products/cline.md) · [Devin](products/devin.md) · [Devin Desktop (formerly Windsurf)](products/windsurf.md) · [Gemini app](products/gemini-app.md) · [Gemini CLI](products/gemini-cli.md) · [Gemini Enterprise (formerly Google Agentspace)](products/gemini-enterprise.md) · [GitHub Copilot](products/github-copilot.md) · [GitHub Copilot coding agent (Copilot in the cloud)](products/github-copilot-coding-agent.md) · [Google Jules](products/google-jules.md) · [goose](products/goose.md) · [Grok app (xAI)](products/grok.md) · [Grok Build (formerly Cursor)](products/cursor.md) · [Hermes Agent](products/hermes-agent.md) · [Jan](products/jan.md) · [Le Chat (now Mistral Vibe)](products/le-chat.md) · [LibreChat](products/librechat.md) · [LM Studio](products/lm-studio.md) · [Microsoft 365 Copilot (and Microsoft Copilot app)](products/microsoft-365-copilot.md) · [Microsoft Copilot Studio](products/copilot-studio.md) · [Open WebUI](products/open-webui.md) · [OpenAI AgentKit (Agent Builder retired)](products/openai-agentkit.md) · [OpenAI Codex (CLI, IDE extension, cloud agent, app)](products/openai-codex.md) · [OpenClaw](products/openclaw.md) · [opencode](products/opencode.md) · [Perplexity](products/perplexity.md) · [Relevance AI](products/relevance-ai.md) · [ServiceNow AI Agents](products/servicenow-ai-agents.md)

**Also on this layer (primary layer elsewhere):** [Salesforce Agentforce](products/agentforce.md) · [Dify](products/dify.md) · [Letta](products/letta.md) · [n8n](products/n8n.md) · [Snowflake Cortex Agents](products/snowflake-cortex-agents.md) · [IBM watsonx Orchestrate](products/watsonx-orchestrate.md)

### [L2 Agent definition](layers/l2-agent-definition.md)
Files and conventions that define an agent without code: AGENTS.md, Agent Skills, rules files, custom-assistant configs.

**Pages (5):** [Agent Skills (SKILL.md format)](products/agent-skills.md) · [AGENTS.md](products/agents-md.md) · [Claude Code plugins and marketplaces](products/claude-code-plugins.md) · [CLAUDE.md and rules files](products/claude-md-and-rules-files.md) · [Custom GPTs, Gems and Claude Projects](products/custom-gpts-and-gems.md)

### [L3 Orchestration SDK / framework](layers/l3-orchestration-framework.md)
Libraries a developer imports or self-hosts to build the agent loop.

**Pages (28):** [Agno](products/agno.md) · [AutoGen](products/autogen.md) · [Claude Agent SDK](products/claude-agent-sdk.md) · [Cloudflare Agents](products/cloudflare-agents.md) · [CrewAI](products/crewai.md) · [Dify](products/dify.md) · [DSPy](products/dspy.md) · [Flowise](products/flowise.md) · [Genkit](products/genkit.md) · [Google Agent Development Kit (ADK)](products/google-adk.md) · [Haystack](products/haystack.md) · [LangChain](products/langchain.md) · [Langflow](products/langflow.md) · [LangGraph](products/langgraph.md) · [Letta](products/letta.md) · [LiveKit Agents](products/livekit-agents.md) · [Llama Stack (now OGX)](products/llama-stack.md) · [LlamaIndex](products/llamaindex.md) · [Mastra](products/mastra.md) · [Microsoft Agent Framework](products/microsoft-agent-framework.md) · [n8n](products/n8n.md) · [OpenAI Agents SDK](products/openai-agents-sdk.md) · [Pipecat](products/pipecat.md) · [Pydantic AI](products/pydantic-ai.md) · [Semantic Kernel](products/semantic-kernel.md) · [smolagents](products/smolagents.md) · [Strands Agents](products/strands-agents.md) · [Vercel AI SDK](products/vercel-ai-sdk.md)

**Also on this layer (primary layer elsewhere):** [Browser Use](products/browser-use.md) · [Databricks Agent Bricks (incl. Mosaic AI Agent Framework)](products/databricks-agent-bricks.md) · [Mistral Agents API (now Mistral Managed Agents + Agents SDK)](products/mistral-agents-api.md) · [Trigger.dev](products/trigger-dev.md)

### [L4 Protocols / interop](layers/l4-protocols.md)
Specifications several independent products implement: MCP, A2A, AG-UI, OpenAPI, tool-calling schemas.

**Pages (9):** [AG-UI (Agent-User Interaction Protocol)](products/ag-ui.md) · [Agent Client Protocol](products/agent-client-protocol.md) · [Agent2Agent Protocol (A2A)](products/a2a.md) · [Agentic Commerce Protocol](products/agentic-commerce-protocol.md) · [Function calling / tool-calling schemas](products/function-calling.md) · [Model Context Protocol (MCP)](products/mcp.md) · [OpenAI-compatible API (Chat Completions / Responses wire format)](products/openai-compatible-api.md) · [OpenAPI Specification (as tool specs)](products/openapi.md) · [OpenTelemetry GenAI semantic conventions](products/otel-genai.md)

### [L5 Tools and supporting services](layers/l5-tools-services.md)
What an agent calls or is observed by: search, sandboxes, browsers, vector DBs, memory, tracing.

**Pages (28):** [Arize Phoenix](products/arize-phoenix.md) · [Braintrust](products/braintrust.md) · [Brave Search API](products/brave-search-api.md) · [Browser Use](products/browser-use.md) · [Browserbase](products/browserbase.md) · [Chroma](products/chroma.md) · [Composio](products/composio.md) · [Daytona](products/daytona.md) · [E2B](products/e2b.md) · [Exa](products/exa.md) · [Firecrawl](products/firecrawl.md) · [Inngest](products/inngest.md) · [LanceDB](products/lancedb.md) · [Langfuse](products/langfuse.md) · [LangSmith](products/langsmith.md) · [Mem0](products/mem0.md) · [Milvus](products/milvus.md) · [pgvector](products/pgvector.md) · [Pinecone](products/pinecone.md) · [Playwright MCP](products/playwright-mcp.md) · [promptfoo](products/promptfoo.md) · [Qdrant](products/qdrant.md) · [Restate](products/restate.md) · [Tavily](products/tavily.md) · [Temporal](products/temporal.md) · [Trigger.dev](products/trigger-dev.md) · [Weaviate](products/weaviate.md) · [Zep](products/zep.md)

**Also on this layer (primary layer elsewhere):** [Alibaba Cloud AgentRun](products/alibaba-cloud-agentrun.md) · [Amazon Bedrock AgentCore](products/bedrock-agentcore.md) · [Cloudflare Agents](products/cloudflare-agents.md) · [Databricks Agent Bricks (incl. Mosaic AI Agent Framework)](products/databricks-agent-bricks.md) · [DigitalOcean Managed Agents (Harness Runtime + Action Gateway)](products/digitalocean-managed-agents.md) · [Modal](products/modal.md)

### [L6 Managed agent platform](layers/l6-managed-agent-platform.md)
A provider runs your agent as a service resource. A tested label (three tests).

**Pages (17):** [Alibaba Cloud AgentRun](products/alibaba-cloud-agentrun.md) · [Amazon Bedrock AgentCore](products/bedrock-agentcore.md) · [Amazon Bedrock Agents (Classic)](products/bedrock-agents.md) · [Claude Managed Agents](products/claude-managed-agents.md) · [CrewAI AMP (Agent Management Platform)](products/crewai-amp.md) · [Databricks Agent Bricks (incl. Mosaic AI Agent Framework)](products/databricks-agent-bricks.md) · [DigitalOcean Managed Agents (Harness Runtime + Action Gateway)](products/digitalocean-managed-agents.md) · [Foundry Agent Service (Microsoft Foundry; formerly Azure AI Foundry Agent Service)](products/azure-ai-foundry-agent-service.md) · [Gemini Enterprise Agent Runtime (Agent Runtime in Gemini Enterprise Agent Platform; formerly Vertex AI Agent Engine)](products/gemini-enterprise-agent-runtime.md) · [IBM watsonx Orchestrate](products/watsonx-orchestrate.md) · [LangSmith Deployment (formerly LangGraph Platform)](products/langgraph-platform.md) · [Letta Cloud](products/letta-cloud.md) · [Mistral Agents API (now Mistral Managed Agents + Agents SDK)](products/mistral-agents-api.md) · [OCI Generative AI Agents](products/oci-generative-ai-agents.md) · [OpenAI Agents API](products/openai-agents-api.md) · [Salesforce Agentforce](products/agentforce.md) · [Snowflake Cortex Agents](products/snowflake-cortex-agents.md)

### [L7 Model API / gateway](layers/l7-model-api-gateway.md)
Tokens in and out over the network; somebody else runs the server. Includes routers and proxies.

**Pages (18):** [Amazon Bedrock](products/amazon-bedrock.md) · [Cerebras Inference](products/cerebras-inference.md) · [Claude API (Anthropic API / Claude Developer Platform)](products/anthropic-api.md) · [Cloudflare AI Gateway](products/cloudflare-ai-gateway.md) · [Fireworks AI](products/fireworks-ai.md) · [Gemini API (Google AI Studio / Gemini Developer API)](products/gemini-api.md) · [GroqCloud (Groq API)](products/groqcloud.md) · [Hugging Face Inference Providers](products/hf-inference-providers.md) · [LiteLLM](products/litellm.md) · [Microsoft Foundry Models (formerly Azure AI Foundry Models, incl. Azure OpenAI)](products/azure-ai-foundry-models.md) · [Mistral AI API (La Plateforme)](products/mistral-api.md) · [OpenAI API (platform)](products/openai-api.md) · [OpenAI Assistants API](products/openai-assistants-api.md) · [OpenAI Responses API](products/openai-responses-api.md) · [OpenRouter](products/openrouter.md) · [Portkey AI Gateway](products/portkey.md) · [Together AI (inference API)](products/together-ai.md) · [Vertex AI (now the "Gemini platform" on Google Cloud)](products/vertex-ai.md)

**Also on this layer (primary layer elsewhere):** [Alibaba Cloud AgentRun](products/alibaba-cloud-agentrun.md) · [Llama Stack (now OGX)](products/llama-stack.md) · [NVIDIA NIM](products/nvidia-nim.md) · [Ollama](products/ollama.md)

### [L8 Inference server](layers/l8-inference-server.md)
The process that loads weights and runs the forward pass.

**Pages (13):** [KServe](products/kserve.md) · [llama.cpp](products/llama-cpp.md) · [LocalAI](products/localai.md) · [MLX-LM](products/mlx-lm.md) · [NVIDIA Dynamo](products/nvidia-dynamo.md) · [NVIDIA NIM](products/nvidia-nim.md) · [Ollama](products/ollama.md) · [Ray Serve (incl. Ray Serve LLM)](products/ray-serve.md) · [SGLang](products/sglang.md) · [TensorRT-LLM](products/tensorrt-llm.md) · [Text Generation Inference (TGI)](products/tgi.md) · [Triton Inference Server (NVIDIA Dynamo-Triton)](products/triton-inference-server.md) · [vLLM](products/vllm.md)

**Also on this layer (primary layer elsewhere):** [AnythingLLM](products/anythingllm.md) · [Jan](products/jan.md) · [LM Studio](products/lm-studio.md)

### [L9 Model artifact](layers/l9-model-artifact.md)
Weights, formats, quantised files, adapters, model families, the hub.

**Pages (14):** [Claude models (Anthropic)](products/claude-models.md) · [DeepSeek models](products/deepseek-models.md) · [Gemini models (Google)](products/gemini-models.md) · [Gemma (Google open-weight)](products/gemma.md) · [GGUF (format)](products/gguf.md) · [GPT models (OpenAI), incl. gpt-oss](products/gpt-models.md) · [Hugging Face Hub](products/hugging-face-hub.md) · [Llama models (Meta)](products/llama-models.md) · [LoRA adapters (LoRA / PEFT)](products/lora-adapters.md) · [Mistral models](products/mistral-models.md) · [ONNX (the format)](products/onnx.md) · [Quantisation formats (AWQ, GPTQ, EXL2/EXL3, bitsandbytes, FP8/NVFP4, MXFP4)](products/quantization-formats.md) · [Qwen (Alibaba)](products/qwen.md) · [safetensors](products/safetensors.md)

**Also on this layer (primary layer elsewhere):** [Ollama](products/ollama.md)

### [L10 ML framework / graph runtime](layers/l10-ml-framework.md)
Tensor frameworks and graph runtimes/compilers that execute a model graph.

**Pages (10):** [Core ML](products/core-ml.md) · [ExecuTorch](products/executorch.md) · [JAX](products/jax.md) · [MLX](products/mlx.md) · [NVIDIA TensorRT](products/tensorrt.md) · [ONNX Runtime](products/onnx-runtime.md) · [OpenVINO](products/openvino.md) · [PyTorch](products/pytorch.md) · [TensorFlow](products/tensorflow.md) · [XLA (OpenXLA)](products/xla.md)

### [L11 Kernels / compute libraries](layers/l11-kernels-libraries.md)
Libraries of tuned kernels that frameworks call.

**Pages (8):** [cuBLAS](products/cublas.md) · [cuDNN](products/cudnn.md) · [CUTLASS (including CuTe and CuTe DSL)](products/cutlass.md) · [FlashAttention](products/flashattention.md) · [ggml](products/ggml.md) · [NCCL](products/nccl.md) · [oneDNN](products/onednn.md) · [Triton (language and compiler)](products/triton-lang.md)

**Also on this layer (primary layer elsewhere):** [CUDA](products/cuda.md) · [Apple Metal (including Metal Performance Shaders and MPS Graph)](products/metal.md) · [AMD ROCm (including HIP)](products/rocm.md)

### [L12 GPU runtime / compiler](layers/l12-gpu-runtime-compiler.md)
The GPU programming model, its compiler and runtime.

**Pages (7):** [AMD ROCm (including HIP)](products/rocm.md) · [Apple Metal (including Metal Performance Shaders and MPS Graph)](products/metal.md) · [CUDA](products/cuda.md) · [OpenCL](products/opencl.md) · [SYCL and oneAPI (Intel DPC++)](products/sycl-oneapi.md) · [Vulkan (compute)](products/vulkan.md) · [WebGPU (and WGSL)](products/webgpu.md)

**Also on this layer (primary layer elsewhere):** [NVIDIA PTX (and the NVCC/NVVM path)](products/ptx.md) · [SPIR-V](products/spir-v.md) · [Triton (language and compiler)](products/triton-lang.md)

### [L13 Driver / OS / container](layers/l13-driver-os-container.md)
Kernel drivers, the operating system, containers and sandboxes, cluster schedulers.

**Pages (7):** [Docker](products/docker.md) · [Firecracker](products/firecracker.md) · [gVisor](products/gvisor.md) · [Kubernetes](products/kubernetes.md) · [Linux kernel](products/linux-kernel.md) · [NVIDIA Container Toolkit](products/nvidia-container-toolkit.md) · [NVIDIA GPU driver](products/nvidia-gpu-driver.md)

### [L14 Compute infrastructure](layers/l14-compute-infrastructure.md)
Machines you rent or own: cloud instances, GPU clouds, serverless GPU, desktops.

**Pages (7):** [Amazon EC2 (GPU and accelerator instances)](products/aws-ec2.md) · [Azure Virtual Machines (GPU sizes)](products/azure-vms.md) · [CoreWeave](products/coreweave.md) · [Google Compute Engine (GPU machines)](products/google-compute-engine.md) · [Lambda Cloud](products/lambda-cloud.md) · [Modal](products/modal.md) · [RunPod](products/runpod.md)

**Also on this layer (primary layer elsewhere):** [Together AI (inference API)](products/together-ai.md)

### [L15 ISA / machine code](layers/l15-isa-machine-code.md)
Instruction sets and code levels: x86-64, AArch64, RISC-V, PTX, SASS, SPIR-V.

**Pages (6):** [Arm AArch64 (NEON, SVE, SME)](products/arm64.md) · [NVIDIA PTX (and the NVCC/NVVM path)](products/ptx.md) · [NVIDIA SASS (machine code)](products/sass.md) · [RISC-V (RVV)](products/risc-v.md) · [SPIR-V](products/spir-v.md) · [x86-64 (AVX-512, AVX10, AMX)](products/x86-64.md)

### [L16 Silicon / hardware](layers/l16-silicon-hardware.md)
Chips and their parts: GPUs, custom accelerators, Apple silicon, HBM.

**Pages (10):** [AMD Instinct (MI300X, MI350/MI355X, MI400)](products/amd-instinct.md) · [Apple silicon (M-series, M5 family)](products/apple-silicon.md) · [AWS Trainium (Trn1, Trn2, Trainium3)](products/aws-trainium.md) · [Google Cloud TPU (v5e, v5p, v6e Trillium, v7 Ironwood)](products/google-tpu.md) · [HBM (High Bandwidth Memory: HBM3, HBM3E, HBM4)](products/hbm.md) · [Intel Gaudi (Gaudi 2, Gaudi 3)](products/intel-gaudi.md) · [NVIDIA Blackwell (B200, GB200, B300/GB300)](products/nvidia-blackwell.md) · [NVIDIA DGX Spark (GB10)](products/dgx-spark.md) · [NVIDIA H100 / H200 (Hopper)](products/nvidia-h100.md) · [NVIDIA Vera Rubin (Rubin GPU, Vera CPU, NVL72)](products/nvidia-rubin.md)

## Same-layer comparisons
- [Agent-definition formats compared (L2)](compare/agent-definition-formats.md)
- [Agent observability and evals: LangSmith vs Langfuse vs Arize Phoenix vs Braintrust](compare/agent-observability.md)
- [Agent protocols: MCP vs A2A vs AG-UI vs Agent Client Protocol](compare/agent-protocols.md)
- [Agent SDKs compared (L3)](compare/agent-sdks.md)
- [Compare: AI accelerators (L16)](compare/ai-accelerators.md)
- [Chat apps compared (L1)](compare/chat-apps.md)
- [Code sandboxes for agents: E2B vs Daytona vs Modal Sandboxes](compare/code-sandboxes.md)
- [Coding agents compared (L1)](compare/coding-agents.md)
- [Compare: GPU clouds (L14)](compare/gpu-clouds.md)
- [Compare: GPU runtimes (L12)](compare/gpu-runtimes.md)
- [Hyperscaler agent runtimes compared (AgentCore, Gemini Agent Runtime, Foundry Agent Service, Claude Managed Agents)](compare/hyperscaler-agent-runtimes.md)
- [Inference servers compared (L8)](compare/inference-servers.md)
- [Low-code agent builders compared (L3)](compare/low-code-agent-builders.md)
- [Managed agent platforms compared (L6)](compare/managed-agent-platforms.md)
- [Compare: ML frameworks and graph runtimes (L10)](compare/ml-frameworks.md)
- [Model formats compared (L9)](compare/model-formats.md)
- [Model gateways and cloud model platforms compared (L7)](compare/model-gateways.md)
- [Open-weight model families compared (L9)](compare/open-weight-model-families.md)
- [Compare: sandbox isolation (L13)](compare/sandbox-isolation.md)
- [Vector databases: Pinecone, Weaviate, Qdrant, Chroma, Milvus, pgvector, LanceDB](compare/vector-databases.md)
- [Voice agent frameworks compared (L3)](compare/voice-agent-frameworks.md)
- [Web search and crawl APIs for agents: Tavily vs Exa vs Brave Search API vs Firecrawl](compare/web-search-apis.md)

## Vendors that span several layers
[Anthropic](vendors/anthropic.md) · [OpenAI](vendors/openai.md) · [Google](vendors/google.md) · [Microsoft](vendors/microsoft.md) · [AWS](vendors/aws.md) · [NVIDIA](vendors/nvidia.md) · [Meta](vendors/meta.md) · [Apple](vendors/apple.md) · [AMD](vendors/amd.md) · [Hugging Face](vendors/hugging-face.md) · [Mistral AI](vendors/mistral-ai.md) · [LangChain](vendors/langchain.md) · [Cloudflare](vendors/cloudflare.md) · [Intel](vendors/intel.md)

## Names that mean several things
| name | what it can mean, by layer |
|---|---|
| Claude | [Claude apps](products/claude-apps.md) and [Claude Code](products/claude-code.md) (L1) · [Claude Agent SDK](products/claude-agent-sdk.md) (L3) · [Claude Managed Agents](products/claude-managed-agents.md) (L6) · [Claude API (Anthropic API / Claude Developer Platform)](products/anthropic-api.md) (L7) · [Claude models (Anthropic)](products/claude-models.md) (L9) |
| Gemini | [Gemini app](products/gemini-app.md), [Gemini CLI](products/gemini-cli.md), [Gemini Enterprise (formerly Google Agentspace)](products/gemini-enterprise.md) (L1) · [Gemini Enterprise Agent Runtime (Agent Runtime in Gemini Enterprise Agent Platform; formerly Vertex AI Agent Engine)](products/gemini-enterprise-agent-runtime.md) (L6) · [Gemini API (Google AI Studio / Gemini Developer API)](products/gemini-api.md) and [Vertex AI (now the "Gemini platform" on Google Cloud)](products/vertex-ai.md) (L7) · [Gemini models (Google)](products/gemini-models.md) (L9) |
| OpenAI "agents" | [OpenAI Agents SDK](products/openai-agents-sdk.md) (L3, a library) · [OpenAI Agents API](products/openai-agents-api.md) (L6, hosted agents) · [OpenAI Responses API](products/openai-responses-api.md) (L7, model API with hosted tools) · [OpenAI AgentKit (Agent Builder retired)](products/openai-agentkit.md) (retired builder; what remains is a UI kit) · [OpenAI Assistants API](products/openai-assistants-api.md) (retired) |
| Copilot | [GitHub Copilot](products/github-copilot.md) and [GitHub Copilot coding agent (Copilot in the cloud)](products/github-copilot-coding-agent.md) (L1, GitHub) · [Microsoft 365 Copilot (and Microsoft Copilot app)](products/microsoft-365-copilot.md) (L1, Microsoft) · [Microsoft Copilot Studio](products/copilot-studio.md) (agent builder, L6 test unresolved) |
| Bedrock | [Amazon Bedrock](products/amazon-bedrock.md) (L7, model API) · [Amazon Bedrock Agents (Classic)](products/bedrock-agents.md) (L6, classic) · [Amazon Bedrock AgentCore](products/bedrock-agentcore.md) (L6, agent runtime) |
| Triton | [Triton Inference Server (NVIDIA Dynamo-Triton)](products/triton-inference-server.md) (L8, NVIDIA) · [Triton (language and compiler)](products/triton-lang.md) (L11, a Python DSL for GPU kernels) |
| TensorRT | [NVIDIA TensorRT](products/tensorrt.md) (L10, graph compiler/runtime) · [TensorRT-LLM](products/tensorrt-llm.md) (L8, LLM server) |
| MLX | [MLX](products/mlx.md) (L10, array framework) · [MLX-LM](products/mlx-lm.md) (L8, LLM runner built on it) |
| llama / ggml / GGUF | [llama.cpp](products/llama-cpp.md) (L8, the engine) · [ggml](products/ggml.md) (L11, its tensor library) · [GGUF (format)](products/gguf.md) (L9, its file format) · [Llama models (Meta)](products/llama-models.md) (L9, Meta's model family) · [Llama Stack (now OGX)](products/llama-stack.md) (L3, now OGX) · [LlamaIndex](products/llamaindex.md) (L3, unrelated company) |
| ACP | [Agent Client Protocol](products/agent-client-protocol.md) (editor to agent) · [Agentic Commerce Protocol](products/agentic-commerce-protocol.md) (checkout) · IBM's Agent Communication Protocol (merged into [Agent2Agent Protocol (A2A)](products/a2a.md)) |
| LangChain | [LangChain](products/langchain.md) and [LangGraph](products/langgraph.md) (L3, libraries) · [LangSmith](products/langsmith.md) (L5, tracing) · [LangSmith Deployment (formerly LangGraph Platform)](products/langgraph-platform.md) (L6, hosted deployment) |
| Letta, CrewAI | [Letta](products/letta.md) / [CrewAI](products/crewai.md) (L3, open-source) · [Letta Cloud](products/letta-cloud.md) / [CrewAI AMP (Agent Management Platform)](products/crewai-amp.md) (L6, the vendor's cloud) |
| CUDA | [CUDA](products/cuda.md) (L12, language, compiler, runtime) · [cuBLAS](products/cublas.md), [cuDNN](products/cudnn.md), [NCCL](products/nccl.md) (L11, libraries) · [NVIDIA GPU driver](products/nvidia-gpu-driver.md) (L13) · [NVIDIA PTX (and the NVCC/NVVM path)](products/ptx.md) and [NVIDIA SASS (machine code)](products/sass.md) (L15) |

## Renames and retirements found on 2026-12-08
Product names moved a lot in 2026. Slugs keep the older, better-known name; titles show the current one. Each row
is sourced on the linked page.

| page | what changed |
|---|---|
| [Grok Build (formerly Cursor)](products/cursor.md) | Cursor became part of SpaceX and was renamed Grok Build (2026-11-30). |
| [Devin Desktop (formerly Windsurf)](products/windsurf.md) | Windsurf became Devin Desktop (2026-06-02). |
| [Le Chat (now Mistral Vibe)](products/le-chat.md) | Le Chat was renamed Mistral Vibe. |
| [Custom GPTs, Gems and Claude Projects](products/custom-gpts-and-gems.md) | Custom GPTs retire 2026-12-11; Gems are being replaced by skills. |
| [OpenAI AgentKit (Agent Builder retired)](products/openai-agentkit.md) | Agent Builder shut down 2026-11-30; hosted agents moved to [OpenAI Agents API](products/openai-agents-api.md). |
| [OpenAI Assistants API](products/openai-assistants-api.md) | Retired 2026-08-26. |
| [Amazon Bedrock Agents (Classic)](products/bedrock-agents.md) | Now "Agents Classic", closed to new customers since 2026-07-30; successor is [Amazon Bedrock AgentCore](products/bedrock-agentcore.md). |
| [Gemini Enterprise Agent Runtime (Agent Runtime in Gemini Enterprise Agent Platform; formerly Vertex AI Agent Engine)](products/gemini-enterprise-agent-runtime.md) | Formerly Vertex AI Agent Engine. |
| [Vertex AI (now the "Gemini platform" on Google Cloud)](products/vertex-ai.md) | Renamed (Gemini Enterprise Agent Platform, then "Gemini platform"). |
| [Microsoft Foundry Models (formerly Azure AI Foundry Models, incl. Azure OpenAI)](products/azure-ai-foundry-models.md), [Foundry Agent Service (Microsoft Foundry; formerly Azure AI Foundry Agent Service)](products/azure-ai-foundry-agent-service.md) | Azure AI Foundry is now Microsoft Foundry. |
| [AutoGen](products/autogen.md), [Semantic Kernel](products/semantic-kernel.md) | AutoGen is archived; Semantic Kernel is superseded by [Microsoft Agent Framework](products/microsoft-agent-framework.md). |
| [Llama Stack (now OGX)](products/llama-stack.md) | Llama Stack is now OGX. |
| [Text Generation Inference (TGI)](products/tgi.md) | Repository archived (2026-03-21). |
| [Model Context Protocol (MCP)](products/mcp.md) | Spec revision 2026-07-28 makes the protocol stateless (no sessions, no initialize handshake). |
| [Langfuse](products/langfuse.md), [Tavily](products/tavily.md), [promptfoo](products/promptfoo.md) | New owners: ClickHouse, Nebius, OpenAI. |

## A fully local stack, layer by layer
"Fully local" here means: after the downloads, nothing leaves your machine. No model API, no hosted tools, no
managed platform. The table walks the layers top to bottom and names what fills each one. Three example
paths follow. Details, versions and limits are on the linked pages; each page has a "Run it locally?" section.

| layer | local choice | note |
|---|---|---|
| [L0 End-user surface](layers/l0-end-user-surface.md) | A browser tab on localhost, a desktop window, or a terminal | The surface is on your own machine. |
| [L1 Application / product](layers/l1-application.md) | Chat: [Open WebUI](products/open-webui.md), [LibreChat](products/librechat.md), [Jan](products/jan.md), [LM Studio](products/lm-studio.md), [AnythingLLM](products/anythingllm.md). Coding: [opencode](products/opencode.md), [Aider](products/aider.md), [Cline](products/cline.md). Personal agent: [Hermes Agent](products/hermes-agent.md), [OpenClaw](products/openclaw.md), [goose](products/goose.md) | Pick apps that accept any OpenAI-compatible endpoint or embed an engine. Jan, LM Studio and AnythingLLM bring their own L8 engine; Open WebUI and LibreChat need one. Apps tied to one vendor's cloud ([Claude apps](products/claude-apps.md), [ChatGPT](products/chatgpt.md), [Gemini app](products/gemini-app.md)) cannot be local. |
| [L2 Agent definition](layers/l2-agent-definition.md) | [AGENTS.md](products/agents-md.md), [Agent Skills (SKILL.md format)](products/agent-skills.md), [CLAUDE.md and rules files](products/claude-md-and-rules-files.md) | Plain files in your repository or home directory. Local by nature. |
| [L3 Orchestration SDK / framework](layers/l3-orchestration-framework.md) | Optional. A framework pointed at your local endpoint, for example [LangGraph](products/langgraph.md), [Pydantic AI](products/pydantic-ai.md), [smolagents](products/smolagents.md), [LlamaIndex](products/llamaindex.md) | Needed only if you write your own agent; the L1 apps above contain their own loop. Vendor SDKs tied to one model family (for example [Claude Agent SDK](products/claude-agent-sdk.md)) do not fit a local-model stack. |
| [L4 Protocols / interop](layers/l4-protocols.md) | [Model Context Protocol (MCP)](products/mcp.md) over stdio for tools; [OpenAI-compatible API (Chat Completions / Responses wire format)](products/openai-compatible-api.md) on localhost between app and engine; [Function calling / tool-calling schemas](products/function-calling.md) | Protocols are specifications: nothing to host. Tool calling depends on the model and the engine's chat template. |
| [L5 Tools and supporting services](layers/l5-tools-services.md) | Local MCP servers such as [Playwright MCP](products/playwright-mcp.md); vector store [Chroma](products/chroma.md), [Qdrant](products/qdrant.md), [LanceDB](products/lancedb.md) or [pgvector](products/pgvector.md); tracing with self-hosted [Langfuse](products/langfuse.md) or [Arize Phoenix](products/arize-phoenix.md); code execution in [Docker](products/docker.md) containers | Web search is the hard one: hosted search APIs ([Tavily](products/tavily.md), [Exa](products/exa.md), [Brave Search API](products/brave-search-api.md)) are not local. A local stack either goes without or runs its own crawler/browser. |
| [L6 Managed agent platform](layers/l6-managed-agent-platform.md) | None | A managed agent platform is by definition run by a provider. The local equivalent is your own process: an L1 app or L3 framework running in a container (L13). |
| [L7 Model API / gateway](layers/l7-model-api-gateway.md) | Optional: [LiteLLM](products/litellm.md) proxy on localhost | Only useful to put one API and key in front of several local engines. No provider API is involved. |
| [L8 Inference server](layers/l8-inference-server.md) | [llama.cpp](products/llama-cpp.md), [Ollama](products/ollama.md), [MLX-LM](products/mlx-lm.md) (Apple), [vLLM](products/vllm.md) or [SGLang](products/sglang.md) (GPU servers), [LocalAI](products/localai.md) | The centre of a local stack: the process that loads the weights. |
| [L9 Model artifact](layers/l9-model-artifact.md) | Open-weight families: [Gemma (Google open-weight)](products/gemma.md), [Qwen (Alibaba)](products/qwen.md), [Llama models (Meta)](products/llama-models.md), [Mistral models](products/mistral-models.md), [DeepSeek models](products/deepseek-models.md). Formats: [GGUF (format)](products/gguf.md) (llama.cpp family), [safetensors](products/safetensors.md) (vLLM, MLX), [Quantisation formats (AWQ, GPTQ, EXL2/EXL3, bitsandbytes, FP8/NVFP4, MXFP4)](products/quantization-formats.md). Source: [Hugging Face Hub](products/hugging-face-hub.md) | Download once, then offline. Closed families ([Claude models (Anthropic)](products/claude-models.md), [GPT models (OpenAI), incl. gpt-oss](products/gpt-models.md), [Gemini models (Google)](products/gemini-models.md)) are API-only and cannot be part of a local stack. Check the licence of the exact model. |
| [L10 ML framework / graph runtime](layers/l10-ml-framework.md) | [PyTorch](products/pytorch.md) (under vLLM), [MLX](products/mlx.md) (under MLX-LM) | llama.cpp skips this layer: it goes straight to its own L11 library. |
| [L11 Kernels / compute libraries](layers/l11-kernels-libraries.md) | [ggml](products/ggml.md) (under llama.cpp), [cuBLAS](products/cublas.md) and [cuDNN](products/cudnn.md) (under PyTorch on NVIDIA), [FlashAttention](products/flashattention.md) | Installed with the engine or framework; you rarely choose these directly. |
| [L12 GPU runtime / compiler](layers/l12-gpu-runtime-compiler.md) | [CUDA](products/cuda.md) (NVIDIA), [Apple Metal (including Metal Performance Shaders and MPS Graph)](products/metal.md) (Apple), [AMD ROCm (including HIP)](products/rocm.md) (AMD), [Vulkan (compute)](products/vulkan.md) (cross-vendor) | Set by your GPU. |
| [L13 Driver / OS / container](layers/l13-driver-os-container.md) | [Linux kernel](products/linux-kernel.md), [NVIDIA GPU driver](products/nvidia-gpu-driver.md), [Docker](products/docker.md) with [NVIDIA Container Toolkit](products/nvidia-container-toolkit.md); macOS on a Mac | The driver and toolkit are what lets a container see the GPU. |
| [L14 Compute infrastructure](layers/l14-compute-infrastructure.md) | Your own desktop, workstation or home server, for example [NVIDIA DGX Spark (GB10)](products/dgx-spark.md) | Owned, not rented. Renting a GPU instance ([RunPod](products/runpod.md), [Lambda Cloud](products/lambda-cloud.md)) is self-hosted, not local. |
| [L15 ISA / machine code](layers/l15-isa-machine-code.md) | [x86-64 (AVX-512, AVX10, AMX)](products/x86-64.md) or [Arm AArch64 (NEON, SVE, SME)](products/arm64.md) on the CPU; [NVIDIA PTX (and the NVCC/NVVM path)](products/ptx.md) then [NVIDIA SASS (machine code)](products/sass.md) on NVIDIA GPUs | Nothing to choose; it follows from the chip. |
| [L16 Silicon / hardware](layers/l16-silicon-hardware.md) | [Apple silicon (M-series, M5 family)](products/apple-silicon.md); a consumer or workstation NVIDIA or AMD GPU (no page yet); [NVIDIA DGX Spark (GB10)](products/dgx-spark.md) | Memory size decides which models fit. |

### Three example paths
1. **Mac.** Browser -> [Open WebUI](products/open-webui.md) -> [Ollama](products/ollama.md) (or [LM Studio](products/lm-studio.md) alone, which is app and engine in one) ->
   GGUF weights of an open-weight model -> ggml or MLX -> [Apple Metal (including Metal Performance Shaders and MPS Graph)](products/metal.md) -> macOS -> [Apple silicon (M-series, M5 family)](products/apple-silicon.md).
   With [MLX-LM](products/mlx-lm.md) instead: safetensors weights -> [MLX](products/mlx.md) -> Metal.
2. **Linux PC with an NVIDIA GPU, single user.** Terminal -> [opencode](products/opencode.md) or [Aider](products/aider.md) -> OpenAI-compatible API on
   localhost -> [llama.cpp](products/llama-cpp.md) server -> [GGUF (format)](products/gguf.md) file -> [ggml](products/ggml.md) -> [CUDA](products/cuda.md) -> [NVIDIA GPU driver](products/nvidia-gpu-driver.md) ->
   [Linux kernel](products/linux-kernel.md) -> the GPU.
3. **Home or office server, several users.** Browser -> [Open WebUI](products/open-webui.md) or [LibreChat](products/librechat.md) -> ([LiteLLM](products/litellm.md)) ->
   [vLLM](products/vllm.md) in [Docker](products/docker.md) with [NVIDIA Container Toolkit](products/nvidia-container-toolkit.md) -> [safetensors](products/safetensors.md) weights -> [PyTorch](products/pytorch.md) ->
   [cuBLAS](products/cublas.md)/[cuDNN](products/cudnn.md) -> [CUDA](products/cuda.md) -> driver -> GPU. Add [Qdrant](products/qdrant.md) or [pgvector](products/pgvector.md) for retrieval and self-hosted
   [Langfuse](products/langfuse.md) for traces.

### What a local stack does not give you
- The closed frontier model families (API-only).
- A managed agent platform (L6) and hosted tools such as provider-run web search or code execution.
- Anything the model's size rules out on your memory budget. Quantisation ([Quantisation formats (AWQ, GPTQ, EXL2/EXL3, bitsandbytes, FP8/NVFP4, MXFP4)](products/quantization-formats.md)) trades quality
  for fit.

## Known weak spots
- Many pages for hardware, ISAs and Khronos/Intel/Arm specifications rest on SECONDARY sources, because the primary
  sites block scripted fetches.
- Model-family pages name 2026 model generations from a single vendor page each.
- "unknown" for A2A support, pricing and session limits is common on L3 and L6 pages; read it as "not found".
- L16 has no page for consumer GPUs; L14 has no page for a plain desktop PC; L0 is a page of kinds, not products.
- Pages were written and checked by AI agents on one day. See [About](about.md).
