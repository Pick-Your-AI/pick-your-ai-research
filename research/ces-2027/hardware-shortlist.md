# CES hardware shortlist (source-checked, bounded)

Issue: Refs [#528](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/528) · Contract: 1.0.0 · Kinds: `accelerator`, `compute_profile` (mapping only; no records proposed)
Status: draft for review · Last researched: 2026-12-03 (vendor sources) · Repository mapping: 2026-12-12 · Source wording: 2026-12-14 · NVIDIA participation: 2026-12-22

This note supplies hardware leads for [#528's cross-domain intake](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/c04ddfa46ab3760989856a5447ffddb874a9e591/research/ces-2027/product-and-infrastructure-intake.md).
The December 8 synthesis (#553) narrows C8 to a processor SKU. The nine hardware leads remain a separate pool.
The component decisions remain with [#10 GPU / Compute](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/10),
[#9 Hosting](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/9),
[#61 runtime measurement](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/61) and
[#509 coverage audit](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/509). It adds no catalog,
pricebook, rule or schema files, and it changes no shared records.

## Scope and timing boundary

- **Event window.** CES 2027 runs Jan. 6–9, 2027 ([S12](#evidence)). The directory landing page
  was a preview shell ([S13](#evidence)). Direct CES 2027 profiles confirm listings for AMD, Intel
  and Qualcomm ([S14–S16](#evidence)). Their profiles do not specify the candidate hardware
  below.
- **Update, 2026-12-22 (first noted in review on 2026-12-14).** NVIDIA's participation in CES 2027 is now
  confirmed by its organizer directory entry, CTA's 2027 featured exhibitor list and the organizer's page for
  NVIDIA's January 6 session ([S17–S19](#evidence)). This replaces the December 3 note that its 2027 listing was
  unverified. It covers company participation only: whether C1–C4 will be shown, measured or available at CES 2027
  stays `unknown`.
- **Starting point.** The hardware shortlist starts from CES 2026 announcements and checks dated follow-ups.
- **Hardware only.** Application evidence goes to Applications #77, and agent-runtime evidence goes to Cloud Agents,
  as #528 directs. Neither is covered here.
- **Evidence grade.** Product claims in the shortlist come from vendor pages checked on 2026-12-03
  and remain `unverified`. Organizer listings establish exhibitor identity only. The December 12 mapping
  below compares repository evidence and adds no new vendor checks or measurements.
- **Model compatibility is `unknown`.** Some vendors make parameter-count claims, such as "up to 200B parameters".
  Those are recorded verbatim as vendor claims. They don't establish compatibility with any catalog model, quantization,
  context length or inference engine. Every candidate × model and candidate × engine pairing is `unknown` until a rule
  is proposed through #40 and supported by measured evidence (#61).

## Candidate shortlist (nine)

These are priority candidates for follow-up, not endorsements or user selections.

| # | Candidate (exact name as published) | Category / likely kind | Publisher claims (verbatim where quoted) | Availability as published | Price as published | Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| C1 | NVIDIA DGX Spark (GB10), plus partner GB10 systems | Desktop system with GB10 candidate → `accelerator` (chip) and on-prem host evidence | For DGX Spark, NVIDIA claims a 35% average llama.cpp improvement on state-of-the-art AI models and support for 100-billion-parameter models | "available now" from Acer, Amazon, ASUS, Dell, GIGABYTE, HP, Lenovo, Micro Center, MSI, PNY (Jan. 2026) | Not stated in CES source | S2 |
| C2 | NVIDIA DGX Station (GB300 Grace Blackwell Ultra superchip) | Deskside system with GB300 candidate → `accelerator` (chip) | 775 GB coherent memory and FP4 precision. NVIDIA claims the system can run models with up to one trillion parameters. | Partners ASUS, Boxx, Dell, GIGABYTE, HP, MSI, Supermicro "starting in spring 2026". The same page also says "later this year" | Not stated | S2 |
| C3 | NVIDIA Jetson T4000 module | Edge module → `accelerator` | "1,200 FP4 TFLOPS and 64GB of memory", "configurable 70-watt envelope" | "now available" (Jan. 5, 2026) | "$1,999 at 1,000-unit volume" (volume figure; currency code and market unspecified; single-unit price unknown) | S3 |
| C4 | NVIDIA Vera Rubin NVL72 / HGX Rubin NVL8 (Rubin GPU) | Datacenter rack/board → `accelerator`; cloud instances → `compute_profile` | Rubin GPU "50 petaflops of NVFP4 compute for AI inference"; "3.6TB/s" NVLink per GPU; HBM capacity not stated | "available from partners the second half of 2026" (Jan.). Later: "Production shipments … set to begin starting this fall" (May 31, 2026) | Not stated | S1, S4 |
| C5 | AMD Ryzen AI Max+ 392 and 388 | APU (unified memory) → `accelerator` | 50 NPU TOPS each; Radeon 8060S; 45–120W cTDP; 392 = 12C/24T, 388 = 8C/16T. Release 1272 associates the 392 and 388 with support for models up to 128 billion parameters with 128GB unified memory | "beginning Q1 2026" from Acer and ASUS | Not stated | S5, S6 |
| C6 | AMD Ryzen AI Halo (developer platform) | Developer mini-PC with Max+ 395 → `accelerator` candidate (processor) | up to 128 GB unified memory and 60 TFLOPS on RDNA 3.5. AMD claimed support for models with up to 200 billion parameters. Its footnote says 200 billion parameters require 128GB unified memory and describes testing including an HP Z2 Mini G1a with Max+ 395 PRO. Windows and Linux | Q2 2026 initially planned. AMD announced shipments via Micro Center in July 2026 and specifies the Max+ 395 configuration for its original US developer platform. Current stock unverified | Not stated in the launch announcement | S5, S6, S9, S10 |
| C7 | AMD Ryzen AI 400 / PRO 400 Series | Laptop APU NPU → `accelerator` | "up to 60 TOPS of NPU AI compute" (HX 475 / HX PRO 475); 55 TOPS (HX 470 / HX PRO 470); 50 TOPS for other models; ROCm 7.2 announced as "upcoming" | Systems "beginning Q1 2026" (Acer, ASUS, Dell, HP, GIGABYTE, Lenovo); desktops "later in Q2 2026" | Not stated | S5, S6 |
| C8 | Intel Core Ultra Series 3 (incl. Core Ultra X9 / X7; footnote SKU X9 388H) | Laptop/edge SoC NPU → `accelerator` | "up to 16 CPU cores, 12 Xe-cores and 50 NPU TOPS" (top SKUs); edge parts "certified for embedded and industrial use cases" | Pre-orders Jan. 6, 2026; "available globally starting Jan. 27, 2026"; edge systems "starting Q1 2026" | Not stated | S7 |
| C9 | Qualcomm Snapdragon X2 Plus | Laptop SoC NPU → `accelerator` | Hexagon NPU "80 TOPS"; 3rd Gen Oryon CPU; core count not stated on the release | "select devices from leading OEMs available for purchase in 1H26" | Not stated | S8 |

**Considered but not shortlisted.** AMD Instinct MI440X and the Helios rack (MI455X) were named at CES 2026
([S6](#evidence)). MI440X has no published memory, performance or availability figures, and Helios has no
availability date ("early look"). AMD Instinct MI500 is "planned to launch in 2027". All three stay on a watchlist
until there are documented specifications.

## Facts not established (unknowns)

| Candidate | Unknown (recorded as `unknown`, not estimated) |
| --- | --- |
| All | Model compatibility (model × quantization × context × engine); supported versions of llama.cpp v0.7.0, vLLM v0.31.0 or TGI v3.3.7 (existing engine records); regional availability beyond what is quoted; retail price |
| C1 | CES source gives no price. The existing hosting note has a separate dated storefront observation (see mapping) |
| C2 | Whether partner shipments began after the stated spring 2026 availability; price |
| C3 | Single-unit / dev-kit price; JetPack/CUDA version pairing; memory bandwidth |
| C4 | HBM capacity and bandwidth per GPU; whether production shipments started after May 31, 2026; per-hour cloud rates |
| C5 | Reproducible model support and ROCm compatibility for the 392/388 SKUs. The Halo platform claims describe a separate configuration |
| C6 | Current stock and exact regional pricing. AMD announced Micro Center shipment in July ([S9](#evidence)) and identifies the Max+ 395 developer platform ([S10](#evidence)). Later PRO 495 variants are distinct configurations and require separate evidence. |
| C7 | Which local-LLM runtimes use the NPU vs GPU; ROCm 7.2 release status after January |
| C8 | Memory capacity/bandwidth; NPU runtime support for LLM engines in the catalog |
| C9 | Core counts and memory type (not in the release body); runtime support for catalog engines on Windows on Arm |

## Candidate-to-existing-record mapping (mapping only)

Repository comparison on 2026-12-12 against [main at 713d220](https://github.com/Pick-Your-AI/pick-your-ai-research/tree/713d22060594552e6d541aa086af9079e22427d0).

There is **no** existing `CatalogItem` for any of the nine candidates. The table links each candidate to existing
records and notes it relates to. It does not edit, extend or supersede any of them.

| Candidate | Existing record or note | Relationship |
| --- | --- | --- |
| C1 DGX Spark | [`research/T2-infrastructure/hosting.md`](../T2-infrastructure/hosting.md) on-prem example (H09, H10, H33) | Same product. hosting.md already records DGX Spark as the on-prem host example with a dated US storefront observation and defers device specs to #10. No accelerator record exists |
| C2 DGX Station | none | New identity for #10 if pursued |
| C3 Jetson T4000 | [`edge-attachable-accelerators.md`](../T2-infrastructure/edge-attachable-accelerators.md) (Hailo-10H, USB/M.2 scope); [`deployment.md`](../T6-deployment-operations/deployment.md) rule D-R46 (Jetson CUDA forward-compatibility class) | Edge note scope is USB/M.2 attachables, so a module would be an adjacent edge category. D-R46 names Jetson as a GPU class but doesn't cover T4000 specifically; applicability is `unknown` |
| C4 Vera Rubin | Datacenter NVIDIA accelerator records, e.g. `catalog/proposals/t2-compute-nvidia-a100-80gb-2026-10-18.json`, `t2-compute-nvidia-l40s-2026-10-16.json`; cloud `compute_profile` records (`t2-compute-aws-*`) | Successor-class datacenter accelerator. No Rubin `compute_profile` exists, and cloud rates are unknown |
| C5 Ryzen AI Max+ 392 and 388 | [Contributor report from #533](https://github.com/Pick-Your-AI/pick-your-ai-research/blob/713d22060594552e6d541aa086af9079e22427d0/research/T2-infrastructure/measurements/ryzen-ai-max-395-llamacpp-2026-10-06.json) | The reported Max+ 395 differs from both C5 processors. Neither inherits the measurements. |
| C6 Ryzen AI Halo | [#533](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/533) and S10 | The original US configuration shares the Max+ 395 with the contributor's Minisforum MS-S1 MAX. These are different systems. The unverified contributor observations remain specific to that Minisforum setup. Halo capacity and performance remain unknown. |
| C7 Ryzen AI 400 | none | NPU-class client compute. The contract fit of NPU-only accelerators for LLM serving is an open #10/#40 question |
| C8 Core Ultra Series 3 | [December 8 intake (#553)](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/553) | SKU 245526 identifies the Core Ultra X9 388H and integrated Arc B390 GPU. The specific OEM system, support for catalog LLM engine versions on the NPU and measured model fit remain open. |
| C9 Snapdragon X2 Plus | none | Same NPU-class question as C7 |
| Pricing (all) | [December 3 pricebooks (#532)](https://github.com/Pick-Your-AI/pick-your-ai-research/pull/532) | The 14 accelerator retail observations and two AWS GPU-hour rates cover other catalog items. None supplies a rate for C1–C9. |

## Evidence

Shortlist sources accessed 2026-12-03; S17–S19 accessed 2026-12-22. Product specifications and availability statements carry the vendor-claim grade (`unverified`). The CES directory establishes organizer listings for companies.

| ID | Publisher and URL | Published | Notes / limitations |
| --- | --- | --- | --- |
| S1 | NVIDIA Newsroom, [Rubin platform release](https://nvidianews.nvidia.com/news/rubin-platform-ai-supercomputer) | 2026-01-05 | Forward-looking availability; no HBM capacity or price |
| S2 | NVIDIA Blog, [DGX Spark and DGX Station](https://blogs.nvidia.com/blog/dgx-spark-and-station-open-source-frontier-models/) | 2026-01-05 | Parameter-count claims are vendor statements; DGX Station partner availability is stated as starting in spring 2026; elsewhere availability is described as later in 2026 |
| S3 | NVIDIA Investor Relations, [Physical AI models / Jetson T4000 release](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Releases-New-Physical-AI-Models-as-Global-Partners-Unveil-Next-Generation-Robots/default.aspx) | 2026-01-05 | Price is a 1,000-unit volume figure |
| S4 | NVIDIA Investor Relations, [Vera Rubin ramps into full production](https://investor.nvidia.com/news/press-release-details/2026/NVIDIA-Vera-Rubin-Ramps-Into-Full-Production-to-Power-Agentic-AI-Factories-Worldwide/default.aspx) | 2026-05-31 | Post-CES timing update; "this fall" only, no month |
| S5 | AMD Investor Relations, [CES 2026 client/graphics/ROCm release (1270)](https://ir.amd.com/news-events/press-releases/detail/1270/amd-expands-ai-leadership-across-client-graphics-and-software-with-new-ryzen-ryzen-ai-and-amd-rocm-announcements-at-ces-2026) | 2026-01-05 | Forward-looking statements; ROCm 7.2 described as upcoming |
| S6 | AMD Investor Relations, [CES 2026 keynote release (1272)](https://ir.amd.com/news-events/press-releases/detail/1272/amd-and-its-partners-share-their-vision-for-ai-everywhere-for-everyone-at-ces-2026) | 2026-01-05 | Model-size claim for the 392 and 388 with 128GB unified memory. MI440X and Helios lack the complete candidate specs. |
| S7 | Intel Newsroom, [Core Ultra Series 3 debut](https://www.intel.com/content/www/us/en/newsroom/news/artificial-intelligence/ces-2026-intel-core-ultra-series-3-debut-first-built-on-intel-18a.html) | 2026-01-05 | The `newsroom.intel.com` URL redirected to a 404 page on the access date, so the `intel.com` copy was used |
| S8 | Qualcomm, [Snapdragon X2 Plus press note](https://www.qualcomm.com/news/releases/2026/01/empowering-professionals-and-aspiring-creators--snapdragon-x2-pl) | 2026-01-05 | No core count, memory or price in the release body |
| S9 | AMD Blog, [Ryzen AI Halo at Micro Center](https://www.amd.com/en/blogs/2026/amd-ryzen-ai-halo-now-available-at-micro-center.html) | 2026-07-06 | AMD announced shipments via its launch partner. Current inventory and price are unverified. |
| S10 | AMD, [Ryzen AI Halo for AI developers](https://www.amd.com/en/products/processors/desktops/ryzen/ryzen-ai-halo.html) | — | AMD identifies the Max+ 395 configuration for its US developer platform. |
| S12 | CES, [ces.tech](https://www.ces.tech/) and [dates and hours](https://www.ces.tech/plan-your-visit/dates-and-hours/) | — | CES 2027: Jan. 6–9, 2027, Las Vegas |
| S13 | CES, [exhibitor directory](https://exhibitors.ces.tech/8_0/index.cfm) | — | CES 2027 landing page displayed a preview shell. |
| S14 | CES, [AMD exhibitor profile](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=0013000001KaM7tAAF) | — | CES 2027 listing. Products to be shown remain unverified. |
| S15 | CES, [Intel exhibitor profile](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=0013000001LXENOAA5) | — | CES 2027 listing. Products to be shown remain unverified. |
| S16 | CES, [Qualcomm exhibitor profile](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008Rq1wAAC) | — | CES 2027 listing. Products to be shown remain unverified. |
| S17 | CES, [NVIDIA Corporation exhibitor profile](https://exhibitors.ces.tech/8_0/exhibitor/exhibitor-details.cfm?exhid=00130000008RqIoAAK) | — | CES 2027 listing at Fontainebleau. Company participation only. |
| S18 | CTA, [CES 2027 Trends to Watch: Artificial Intelligence](https://www.ces.tech/media/t5cjuely/ces-2027-trends-to-watch-ai.pdf) | — | Featured exhibitor list names NVIDIA at Fontainebleau. Company participation only. |
| S19 | CES, [Physical AI From Concept to Production, presented by NVIDIA](https://www.ces.tech/schedule/physical-ai-from-concept-to-production-presented-by-nvidia/) | — | Session listed for Wednesday, January 6 at Fontainebleau. Company participation only. |

## Compatibility proposals

None. Any candidate × model, engine, driver or hosting rule needs a [rule proposal](../../templates/rule-proposal.md)
reviewed through [#40](https://github.com/Pick-Your-AI/pick-your-ai-research/issues/40). Until then the outcome is
`unknown`.

## Pricing and capacity

Unpriced. The only price in the cited CES releases is C3's 1,000-unit volume figure; currency code and market are unspecified. It cannot supply a single-unit rate. No
capacity or throughput estimate is made.

## Structured artifacts

None. `spec_accelerator` requires `accelerator_type`, `vendor`, `model_name`, `vram_gb`, `backends` and `precisions`.
The CES sources don't document complete backend and precision lists for any candidate. C4 has no memory capacity. For
the unified-memory and NPU parts (C1, C5–C9), how `vram_gb` should be interpreted is a #10/#40 question, not something
to fill by assumption. These facts stay in this note.

## Open questions and handoffs (proposed, not accepted)

| Gap | Proposed receiver | Status |
| --- | --- | --- |
| Accelerator identities for C1–C9, and whether NPU-only parts (C7–C9) fit `accelerator` | #10 owner / #40 for contract fit | Not requested; no acceptance recorded |
| Measured local-LLM capacity for C1, C5/C6 and C3 | #61, alongside the merged #533 contributor observations for the Strix Halo family | Not requested |
| Dated rates (retail, cloud Rubin instances) | Pricebook owner; the merged #532 pricebooks cover other items | Not requested |
| Qualified structured evidence handoff | Catalog Pipeline #20 or hardware and tool pilot #79 (per #528) | None qualified yet |
| Re-run against CES 2027 announcements after Jan. 9, 2027 | #528 assignee | Pending event |
