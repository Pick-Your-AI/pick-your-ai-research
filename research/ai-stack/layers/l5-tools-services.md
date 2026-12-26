---
title: L5 Tools and supporting services
layer: L5
---
# L5 Tools and supporting services

L5 holds the **services an agent calls, or is observed by**, that are neither the model (L7-L9) nor the agent
runtime (L3 framework, L6 managed platform). Typical examples: a web-search API the agent queries, a sandbox where
it runs code, a remote browser it drives, a vector database or memory store it reads from and writes to, a
tracing/eval backend that records what it did, and integration hubs that broker access to SaaS tools. Pages use
`role: supporting-service` (or `library` for a locally embedded tool). Many products exist both as open source and
as a vendor cloud; that is **one page** with `operated_by: hybrid`, and the page says which part is which.

## What belongs here and what does not
- Belongs: a callable tool or data/observability service with its own API (or MCP server), usable from more than
  one agent framework.
- Does not belong: the protocol used to call it (L4, e.g. [MCP](../products/mcp.md)); the framework that
  decides when to call it (L3); a hosted agent runtime that bundles tools (L6); the isolation technology under a
  sandbox (L13: [Firecracker](../products/firecracker.md), [gVisor](../products/gvisor.md),
  [Docker](../products/docker.md)); rented machines (L14; [Modal](../products/modal.md) is L14 with also L5
  because it ships a sandbox API).

### Boundary tests
1. *Does the agent invoke it (or send telemetry to it) through an API, and could the agent run without it?* If
   yes, L5.
2. *Does it run the agent loop itself?* Then it is L3 (library) or L6 (managed). A product that does both (e.g.
   Browser Use: an agent loop plus a hosted browser service) gets `also_layers`.
3. *Is it a model-API vendor's built-in tool* (hosted web search or code execution inside a model API)? Then it is
   described on that L7 page or the L6 page, and mentioned here in compare pages as plain text.
4. A single MCP server is an L5 tool; MCP is L4.

## Sub-kinds (compare only within one sub-kind)
| sub-kind | job | pages |
|---|---|---|
| web search / crawl APIs | search the web, fetch and clean pages for an LLM | [Tavily](../products/tavily.md), [Exa](../products/exa.md), [Brave Search API](../products/brave-search-api.md), [Firecrawl](../products/firecrawl.md) |
| code sandboxes | run untrusted, model-written code in isolation | [E2B](../products/e2b.md), [Daytona](../products/daytona.md), [Modal](../products/modal.md) (L14, also L5) |
| browsers | headless/remote browsers and browser-automation tools for agents | [Browserbase](../products/browserbase.md), [Playwright MCP](../products/playwright-mcp.md), [Browser Use](../products/browser-use.md) |
| vector databases | store embeddings, similarity + filtered/hybrid search | [Pinecone](../products/pinecone.md), [Weaviate](../products/weaviate.md), [Qdrant](../products/qdrant.md), [Chroma](../products/chroma.md), [Milvus](../products/milvus.md), [pgvector](../products/pgvector.md), [LanceDB](../products/lancedb.md) |
| memory stores | long-term agent/user memory built on top of a DB | [Mem0](../products/mem0.md), [Zep](../products/zep.md) |
| tracing / eval backends | record traces, run evals, manage prompts | [LangSmith](../products/langsmith.md), [Langfuse](../products/langfuse.md), [Arize Phoenix](../products/arize-phoenix.md), [Braintrust](../products/braintrust.md), [promptfoo](../products/promptfoo.md) (eval CLI) |
| tool integration hubs | many SaaS tools behind one auth + API/MCP surface | [Composio](../products/composio.md) |

## Comparison tables (one per sub-kind)
Columns: product, vendor, operated_by, license, MCP server available?, key limits. Each cell is sourced on the
linked product page.

### Web search / crawl APIs (compare: [web search APIs](../compare/web-search-apis.md))
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [Tavily](../products/tavily.md) | Nebius (acquired 2026) | provider-managed | proprietary | yes, official remote | free 1,000 credits/month; 100 req/min free, up to 1,500 paid |
| [Exa](../products/exa.md) | Exa | provider-managed | proprietary | yes, official remote | Starter $10 credits/month; 10-50 QPS by plan; Research API retired 2026-04-01 |
| [Brave Search API](../products/brave-search-api.md) | Brave Software | provider-managed | proprietary (MCP server MIT) | yes, official (stdio/HTTP) | $5 credit/month, then per request; 50 req/s Search (SECONDARY) |
| [Firecrawl](../products/firecrawl.md) | Firecrawl | hybrid | AGPL-3.0 server; MIT SDKs and MCP | yes, official + hosted keyless | 1,000 free credits/month; free 10 req/min scrape |

### Code sandboxes (compare: [code sandboxes](../compare/code-sandboxes.md))
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [E2B](../products/e2b.md) | E2B | hybrid | Apache-2.0 runtime; cloud proprietary | old server deprecated; MCP gateway inside sandboxes | Firecracker microVM; run cap 1 h Hobby / 24 h Pro; 10 / 100 concurrent |
| [Daytona](../products/daytona.md) | Daytona | hybrid (public AGPL repo frozen June 2026) | AGPL-3.0 (frozen) + proprietary cloud | yes, official via CLI | containers by default, VM class available; Tier 1 pool 10 vCPU / 20 GiB |
| [Modal](../products/modal.md) (L14, also L5) | Modal Labs | provider-managed | proprietary | not on page | gVisor containers or microVMs; limits not captured |

### Browsers
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [Browserbase](../products/browserbase.md) | Browserbase | provider-managed | proprietary (archived MCP repo Apache-2.0) | yes, official hosted `mcp.browserbase.com/mcp` | Free: 1 browser-hour, 3 concurrent; paid 25-250+ concurrent |
| [Playwright MCP](../products/playwright-mcp.md) | Microsoft | local | Apache-2.0 | it is an MCP server | local process; no service limits; pre-1.0 (v0.0.86) |
| [Browser Use](../products/browser-use.md) (also L3) | Browser Use | hybrid | MIT library; Cloud proprietary | yes (`browser-use --mcp`) | Cloud: 10 concurrent at $0, browser max 240 min |

### Vector databases (compare: [vector databases](../compare/vector-databases.md))
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [Pinecone](../products/pinecone.md) | Pinecone | provider-managed | proprietary | yes, official | Starter: 5 indexes, 2 GB, us-east-1 |
| [Weaviate](../products/weaviate.md) | Weaviate | hybrid | BSD-3-Clause + enterprise `wl/` | built in (preview, v1.37.1+) | Cloud limits unknown |
| [Qdrant](../products/qdrant.md) | Qdrant | hybrid | Apache-2.0 | yes, official | Cloud free tier (numbers unknown) |
| [Chroma](../products/chroma.md) | Chroma | hybrid | Apache-2.0 | yes, official | Cloud $5 free credit (README) |
| [Milvus](../products/milvus.md) | LF AI & Data (Zilliz major contributor) | hybrid (Zilliz Cloud) | Apache-2.0 | yes, by Zilliz | unknown |
| [pgvector](../products/pgvector.md) | pgvector project | hybrid (inside your or a managed Postgres) | PostgreSQL licence | none from project | indexed `vector` max 2,000 dims (`halfvec` 4,000) |
| [LanceDB](../products/lancedb.md) | LanceDB | hybrid | Apache-2.0 (Enterprise commercial) | unknown | embedded: none |

### Memory stores
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [Mem0](../products/mem0.md) | Mem0 | hybrid (library, self-hosted server, Platform) | Apache-2.0 (Platform proprietary) | yes, official hosted `mcp.mem0.ai` | Platform limits unknown; benchmark features Platform-only (README) |
| [Zep](../products/zep.md) | Zep AI | hybrid (Zep Cloud; Graphiti OSS; Community Edition deprecated) | Cloud proprietary; Graphiti Apache-2.0 | hosted MCP (SECONDARY); Graphiti ships an MCP server | free tier exists, numbers unconfirmed |

### Tracing / eval backends (compare: [agent observability](../compare/agent-observability.md))
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [LangSmith](../products/langsmith.md) | LangChain Inc | hybrid (self-host = Enterprise) | proprietary; SDK MIT | yes, hosted Remote MCP | Plus $39/seat/month incl. 10K traces |
| [Langfuse](../products/langfuse.md) | ClickHouse (acquired 2026) | hybrid | MIT + `ee/` | yes, official | Cloud Hobby 50k units/month |
| [Arize Phoenix](../products/arize-phoenix.md) | Arize AI | hybrid (Phoenix self-host; Arize AX commercial) | Elastic License 2.0 | yes, built in at `/mcp` | self-hosted: none; AX pricing unknown |
| [Braintrust](../products/braintrust.md) | Braintrust Data | hybrid (data plane in your cloud, Enterprise) | proprietary | yes, hosted | $0 plan, limits unknown |
| [promptfoo](../products/promptfoo.md) (eval CLI) | OpenAI (acquisition announced 2026-03-09) | hybrid | MIT | no server confirmed (MCP Proxy product is MARKETING) | unknown |

### Tool integration hubs
| product | vendor | operated_by | license | MCP server? | key limits |
|---|---|---|---|---|---|
| [Composio](../products/composio.md) | Composio (Sampark Inc.) | provider-managed | proprietary service; SDK MIT | yes, per-user session MCP endpoints | Hobby: 100,000 tool calls/month, 2,000 req/min |

## Depends on below / serves above
- Depends on: L13 isolation and containers (sandboxes on Firecracker microVMs, gVisor or containers; databases
  on Docker/Kubernetes), L14 compute (the vendor's cloud), sometimes L7 (embedding or rerank models called by a
  vector DB or memory service).
- Serves above: called by L3 frameworks and L6 platforms (directly, via SDKs, or via L4
  [MCP](../products/mcp.md)); tracing backends ingest L4 [OTel GenAI](../products/otel-genai.md) spans.

## Open questions
- Hosted tools inside model APIs (web search, code execution, file search in the OpenAI/Anthropic/Gemini APIs)
  compete with L5 products but live on L7/L6 pages.
- Memory: Mem0/Zep sit on top of vector or graph DBs; they are compared with each other, not with the DBs.
