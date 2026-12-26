# Glossary (draft, v0.1.0)

Status: draft for discussion. It changes nothing in the imported v1 contract.

## Why

Catalog words carry several meanings. "Context" can be the model's window, the tokens a build asks for, a policy cap, or KV-cache memory. "Model" can be a family, a release or a downloadable artifact. "4-bit" can be a scheme name or bits per weight. A person resolves this from the conversation. A rules engine comparing fields can't, so it gives wrong results without raising an error.

Today the contract's rules (`baseline/core-ruleset.json`) and schemas name fields, but nothing states what each field means. Defining a field with more words loops back on itself ("context means context length").

## Design

- **Concepts, not words.** Each meaning has a stable ID (`term.context.window_tokens`). Words are `pref_label` / `alt_labels`, and one word may label several concepts.
- **Operational definitions.** Each concept states `datatype`, `unit`, `measured_by` and an `example`, so a definition points to a measurement and never back to another word.
- **Explicit confusions.** `not_to_confuse_with` lists the neighbouring concepts a label could be mistaken for.
- **Tied to the contract.** `contract_refs` points to the schema pointers, metrics and rule IDs that use the concept:
  `catalog:<kind>:<pointer>`, `selection:<pointer>`, `metric:<name>`, or a `rule.*` ID.
- **Open gaps are marked.** `open_question` flags concepts the contract does not yet carry (family/release/artifact split, bits per weight, unified memory, GB vs GiB).
- **Stability.** A published ID never changes meaning. If a meaning changes, the old ID is deprecated and a new one is added. The vocabulary is CC0. The shape follows W3C SKOS (`prefLabel`/`altLabel`/`broader`) so it can be exported to SKOS or schema.org `DefinedTermSet`.

## Files

- `glossary.schema.json`: JSON Schema for `terms.json`
- `terms.json`: 30 seed concepts, taken from the pointers and metrics in `core-ruleset.json`
- `check_glossary.py`: checks the schema, ID uniqueness, that cross-references resolve, and that every rule pointer and metric in `core-ruleset.json` is covered (reported, not enforced, while this is a draft)

## Downstream

- **pick-your-ai-schema**: a `term` table, with columns and rules annotated with term IDs
- **pick-your-ai-data-quality**: fail fields or rules that have no term or only an ambiguous label
- **voice-builder** `app/dictionary.json`: `meant` resolves to a term ID when the word is ambiguous

## Not decided

Where this lives long-term (contract v1.1 vs. separate vocabulary), who approves new terms, and GB vs GiB.
