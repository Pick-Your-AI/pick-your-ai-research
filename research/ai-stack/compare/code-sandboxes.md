---
title: "Code sandboxes for agents: E2B vs Daytona vs Modal Sandboxes"
layer: L5
---
# Code sandboxes for agents: E2B vs Daytona vs Modal Sandboxes

Code sandboxes are an [L5](../layers/l5-tools-services.md) sub-kind: a service where an agent runs model-written
code, shell commands and file operations in isolation from your machine and from other tenants. This page compares
the three products with pages; the isolation technology underneath is L13
([Firecracker](../products/firecracker.md), [gVisor](../products/gvisor.md),
[Docker](../products/docker.md)-style containers). Product facts are sourced on the linked pages (accessed
2026-12-08) unless a source is given here.

## Side by side
| | [E2B](../products/e2b.md) | [Daytona](../products/daytona.md) | [Modal](../products/modal.md) Sandboxes |
|---|---|---|---|
| Product's main layer | L5 | L5 | L14 serverless compute, also L5 via the Sandbox API |
| operated_by | hybrid (cloud + Apache-2.0 runtime) | hybrid on paper; public AGPL-3.0 repo frozen at v0.190.0 since June 2026, maintained platform is cloud | provider-managed |
| Isolation | one Firecracker microVM per sandbox, own network namespace, egress firewall | Linux containers by default (runtime not named); separate VM class (Linux VM, Windows), GPU and macOS sandboxes | "gVisor containers or hardware-virtualized microVMs" |
| Session length | max continuous run 1 h (Hobby), 24 h (Pro); default timeout 5 min; pause/resume resets | auto-stop after 15 min idle by default (SECONDARY); archive to object storage | not captured on the page |
| Concurrency / quotas | Hobby 10 concurrent, Pro 100 (+ add-ons up to 1,100) | org-wide vCPU/RAM/disk pools by tier (Tier 1: 10 vCPU / 20 GiB / 30 GiB) | not captured |
| SDKs | JavaScript/TypeScript, Python, CLI | Python, TypeScript, Ruby, Go, Java, CLI | Python, JavaScript, Go |
| MCP | old official MCP server deprecated; an MCP gateway inside sandboxes exposes Docker MCP Catalog servers | official MCP server run via the Daytona CLI | not on the page |
| Self-host | yes: single-node "Embed" (Docker Compose on Linux with KVM); multi-node via Enterprise | only the frozen public snapshot | no |

## Hosted code-execution tools inside model APIs (for contrast, not L5 products)
Model APIs ship their own sandboxes as built-in tools. They are part of the L7 API (the model provider runs the
container and the model decides when to call it), so they have no pages here; they are listed because they are
the usual alternative to adding an L5 sandbox.
- **Anthropic API, code execution tool**: Python and Bash in a sandboxed container with **no internet access**;
  1 CPU, 5 GiB RAM, 5 GiB workspace; container reusable by ID, checkpointed after about 5 minutes of inactivity,
  expires 30 days after creation; tool versions `code_execution_20250825`, `code_execution_20260120` (adds REPL
  state persistence and programmatic tool calling), `code_execution_20260521`; 1,550 free hours per organization per month, then
  $0.05 per container-hour (5-minute minimum; free when used together with the newer web search/fetch tools). VERIFIED, https://docs.claude.com/en/docs/agents-and-tools/tool-use/code-execution-tool.md
  (2026-12-08). See [Anthropic API](../products/anthropic-api.md).
- **OpenAI API, Code Interpreter tool** (Responses API): Python in a "fully sandboxed virtual machine" container;
  default 1 GB memory tier, larger via `memory_limit` (e.g. `"4g"`); containers created automatically or via
  `/v1/containers`; a container **expires after 20 minutes without use** and its data is discarded. VERIFIED,
  https://developers.openai.com/api/docs/guides/tools-code-interpreter (2026-12-08). See
  [OpenAI API](../products/openai-api.md).
- **Gemini API, code execution**: the model generates and runs Python; maximum runtime 30 seconds; a fixed set of
  libraries, and "you can't install your own libraries". VERIFIED,
  https://ai.google.dev/gemini-api/docs/code-execution (2026-12-08). See [Gemini API](../products/gemini-api.md).

## How to choose
- Hard multi-tenant isolation for untrusted code: microVM-based options (E2B; Modal microVM mode; Daytona's VM
  class). Default Daytona sandboxes are containers sharing a host kernel.
- Long-lived dev-box-like sandboxes with snapshots and many OS types: Daytona (cloud).
- You need GPUs next to the sandbox or already run on Modal: Modal Sandboxes.
- You must self-host: E2B's runtime (Linux + KVM, single node unless Enterprise). Daytona's public code is frozen.
- Short data-analysis snippets inside a chat: the model API's own code-execution tool may be enough; note the
  limits above (no internet on Anthropic's, 20-minute idle expiry on OpenAI's, 30-second runs on Gemini's).

## Gaps
Per-second prices for all three, Modal sandbox session limits, Daytona's container runtime, and self-host feature
parity with the clouds are unknown (not read).
