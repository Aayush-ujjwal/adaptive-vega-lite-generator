# Adaptive Vega-Lite Specification Generator from Tabular Data

An end-to-end specialized LLM pipeline built for the **Adaptive Intelligence Challenge (Adaption × HackCulture)** that translates noisy, real-world tabular datasets (CSV/JSON) and business questions into executable, schema-grounded **Vega-Lite v5** JSON visualization specifications.

## Links & Artifacts
- **Kaggle Dataset (1,000 Instruction Pairs + Starter Notebook):** [Adaptive Table-to-Vega-Lite Instruction Dataset](https://www.kaggle.com/datasets/aayushujjwal/adaptive-table-to-vega-lite-instruction-dataset)
- **Hugging Face Fine-Tuned Model:** [aayushujjwal/adaption_table_to_vega_lite](https://huggingface.co/aayushujjwal/adaption_table_to_vega_lite)
- **Base Model:** `NVIDIA Nemotron 3 Super 120B`

---

## Problem Statement
General-purpose LLMs frequently hallucinate column names, emit broken JSON syntax, or select poor visual encodings when asked to generate charts from messy enterprise tables containing missing values, skewed distributions, or high-cardinality categories.

## Solution Overview
![Dataset Telemetry](assets/ss%20adaption%20.png)
1. **Synthetic Data Engineering (`Adaptive Data`):**
   - Generated **1,000 structured instruction-completion pairs** (`table_to_vega_lite`) across e-commerce, SaaS, logistics, and financial KPIs.
   - Explicitly injected real-world tabular anomalies (missing values, skewed numeric distributions, high-cardinality dimensions) to train robust chart selection and filtering logic.
   - **Data Telemetry:** Quality Score **8.6 (Grade B)** | Diversity Score **0.70**.
2. **Strict Schema-Grounded Output Format:**
   - Every completion enforces a zero-filler JSON object with three keys:
     - `chart_type`: One of `bar`, `line`, `scatter`, `heatmap`, or `box_plot`.
     - `vega_lite_spec`: Executable Vega-Lite v5 specification strictly bound to exact input column names.
     - `rationale`: Concise 2-sentence explanation justifying the visual encoding and anomaly handling.
3. **Automated Fine-Tuning (`AutoScientist`):**
   - Augmented the seed dataset to **19,700 training pairs** and fine-tuned **NVIDIA Nemotron 3 Super 120B** via Adaption's AutoScientist workflow.

---
## AutoScientist Evaluation Results

* **Benchmark Gain:** **+39.1%** improvement over the base model (`NVIDIA Nemotron 3 Super 120B`) via Adaption's **AutoScientist** workflow.
* **Key Focus:** Schema-grounded column binding, valid Vega-Lite v5 JSON syntax, and anomaly-aware visual encoding.

## Dataset Expansion Breakdown

Through Adaption's **Adaptive Data** visualization analysis (5,000-row augmented snapshot), expansion sources cleanly separate core domain depth from cross-domain generalization:

* **Data analysis & visualization:** **2,593 rows** (93.6% domain-specific / 2,428 rows, 6.4% original / 165 rows)
* **Cross-domain diversity:** **2,407 rows** (100% domain-diversity across 11 other domains: code, corporate business, math, technology, science, writing/editing/communication, how-to, market analysis, history, academic education, and language)

![Expansion sources by domain](assets/Expansion%20sources%20by%20domain.png)

## Example Output Schema

```json
{
  "chart_type": "scatter",
  "vega_lite_spec": {
    "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
    "mark": "point",
    "encoding": {
      "x": {"field": "longitude", "type": "quantitative"},
      "y": {"field": "latitude", "type": "quantitative"}
    }
  },
  "rationale": "A scatter plot is selected to visualize the geographic distribution of stores using latitude and longitude coordinates. The specification filters out records with missing coordinates or invalid status values to ensure only consistent data points are rendered."
}
```
