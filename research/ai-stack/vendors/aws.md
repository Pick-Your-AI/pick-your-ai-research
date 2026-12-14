---
title: AWS (vendor)
---
# AWS

A vendor is a group of products, not a product. This page only lists AWS's pages in the AI Stack section by layer; every capability claim, source and date is on the product page. 

Back to the hub: [AI Stack](../README.md)

## Products by layer

| layer | product | role | operated by | also on |
|---|---|---|---|---|
| [L3 Orchestration SDK / framework](../layers/l3-orchestration-framework.md) | [Strands Agents](../products/strands-agents.md) | sdk-framework | self-hosted | - |
| [L6 Managed agent platform](../layers/l6-managed-agent-platform.md) | [Amazon Bedrock AgentCore](../products/bedrock-agentcore.md) | managed-platform | provider-managed | L5 |
| [L6 Managed agent platform](../layers/l6-managed-agent-platform.md) | [Amazon Bedrock Agents (Classic)](../products/bedrock-agents.md) | managed-platform | provider-managed | - |
| [L7 Model API / gateway](../layers/l7-model-api-gateway.md) | [Amazon Bedrock](../products/amazon-bedrock.md) | model-api | provider-managed | - |
| [L13 Driver / OS / container](../layers/l13-driver-os-container.md) | [Firecracker](../products/firecracker.md) | os-infra | self-hosted | - |
| [L14 Compute infrastructure](../layers/l14-compute-infrastructure.md) | [Amazon EC2 (GPU and accelerator instances)](../products/aws-ec2.md) | compute | provider-managed | - |
| [L16 Silicon / hardware](../layers/l16-silicon-hardware.md) | [AWS Trainium (Trn1, Trn2, Trainium3)](../products/aws-trainium.md) | hardware | provider-managed | - |

Layers covered: L3, L6, L7, L13, L14, L16. Layers with no AWS page in this section: L1, L2, L4, L5, L8, L9, L10, L11, L12, L15.
A missing layer means "no page here", not "no product".

## Reading note

Products of one vendor on different layers are not alternatives to each other: they stack. Compare a product only with products on the same layer (see the layer page).
