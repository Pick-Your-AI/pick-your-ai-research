# Dataset viewer receipt: four training populations

Checked the publisher’s `/size` response for the default configuration. Each response was complete. The table records the response header `X-Revision`, not an assumption about the live URL.

| Dataset and pinned card | UTC observed | X-Revision | Default split rows | Count used by the proposal |
|---|---|---|---|---|
| [databricks/databricks-dolly-15k](https://huggingface.co/datasets/databricks/databricks-dolly-15k/blob/bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a/README.md) · [size response](https://datasets-server.huggingface.co/size?dataset=databricks/databricks-dolly-15k) | 2026-12-05T13:51:34+00:00 | `bdd27f4d94b9c1f951818a7da7fd7aeea5dbff1a` | `train`: 15,011 | `train`: 15,011 |
| [OpenAssistant/oasst1](https://huggingface.co/datasets/OpenAssistant/oasst1/blob/fdf72ae0827c1cda404aff25b6603abec9e3399b/README.md) · [size response](https://datasets-server.huggingface.co/size?dataset=OpenAssistant/oasst1) | 2026-12-05T13:51:34+00:00 | `fdf72ae0827c1cda404aff25b6603abec9e3399b` | `train`: 84,437; `validation`: 4,401 | `train`: 84,437 |
| [teknium/OpenHermes-2.5](https://huggingface.co/datasets/teknium/OpenHermes-2.5/blob/b82037821055c377bed0d495e72e46de3bc72e84/README.md) · [size response](https://datasets-server.huggingface.co/size?dataset=teknium/OpenHermes-2.5) | 2026-12-05T13:51:35+00:00 | `b82037821055c377bed0d495e72e46de3bc72e84` | `train`: 1,001,551 | `train`: 1,001,551 |
| [HuggingFaceH4/ultrachat_200k](https://huggingface.co/datasets/HuggingFaceH4/ultrachat_200k/blob/8049631c405ae6576f93f445c6b8166f76f5505a/README.md) · [size response](https://datasets-server.huggingface.co/size?dataset=HuggingFaceH4/ultrachat_200k) | 2026-12-05T13:51:35+00:00 | `8049631c405ae6576f93f445c6b8166f76f5505a` | `train_sft`: 207,865; `test_sft`: 23,110; `train_gen`: 256,032; `test_gen`: 28,304 | `train_sft`: 207,865 |

To repeat: request the size URL, read `X-Revision`, and select that configuration and split. If the revision changes, record it as a new observation. The live endpoint may no longer return the historical revision.

These are viewer row counts. They do not establish unique examples, content quality, license clearance or permission to redistribute data. No rows were copied.
