# Adaptive Vega-Lite Specification Generator

A specialized instruction-tuned language model that converts raw, noisy tabular datasets (CSV or JSON) and analytical questions into valid, schema-grounded **Vega-Lite v5** visualization specifications.

Built for the **Adaptive Intelligence Challenge** (Adaption × HackCulture).

---

## Problem Statement
General-purpose LLMs often hallucinate column names, output malformed JSON, or select misleading chart encodings when handling messy real-world datasets (such as skewed distributions, missing values, and high-cardinality categories). This project fine-tunes a specialized model to enforce strict JSON output structure and accurate visual encoding.

## Output Schema
For every tabular input and business question, the model outputs a strict JSON object with three keys:
- **`chart_type`**: One of `bar`, `line`, `scatter`, `heatmap`, or `box_plot`.
- **`vega_lite_spec`**: A valid, minimal Vega-Lite v5 JSON specification mapped strictly to the input table's column names.
- **`rationale`**: A concise 2-sentence explanation justifying the chart selection and how it handles data anomalies.

## Dataset & Training (`table_to_vega_lite`)
- **Dataset Size**: 1,000 synthetic instruction pairs generated using **Adaption's Adaptive Data** engine.
- **Domains**: E-commerce sales, SaaS metrics, logistics, and financial KPIs.
- **Edge Cases Covered**: Skewed distributions, null/missing values, and high-cardinality categorical fields.
- **Training & Benchmarking**: Fine-tuned and evaluated against the base model using **Adaption's AutoScientist** workflow.

## Artifacts & Links
- **Hugging Face Model**: *(Add link after AutoScientist training completes)*
- **Kaggle Dataset / Model**: *(Add link after AutoScientist training completes)*

## Evaluation Metrics
| Metric | Base Model | Fine-Tuned Model |
| :--- | :---: | :---: |
| Valid JSON Output (%) | — | — |
| Exact Column Grounding (%) | — | — |
| Vega-Lite v5 Schema Validity (%) | — | — |

*(Benchmark table will be updated upon completion of the AutoScientist evaluation run.)*
