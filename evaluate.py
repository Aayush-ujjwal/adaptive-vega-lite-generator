import json
import re
from typing import Any, Dict, List

ALLOWED_CHARTS = {"bar", "line", "scatter", "heatmap", "box_plot"}


def validate_prediction(raw_output: str, expected_columns: List[str]) -> Dict[str, Any]:
    """Validates model JSON output against schema and input table columns."""
    result = {
        "valid_json": False,
        "valid_keys": False,
        "valid_chart_type": False,
        "valid_vega_lite": False,
        "columns_grounded": False,
    }

    try:
        parsed = json.loads(raw_output.strip())
        result["valid_json"] = True
    except json.JSONDecodeError:
        return result

    required_keys = {"chart_type", "vega_lite_spec", "rationale"}
    if not isinstance(parsed, dict) or not required_keys.issubset(parsed.keys()):
        return result
    result["valid_keys"] = True

    if parsed.get("chart_type") in ALLOWED_CHARTS:
        result["valid_chart_type"] = True

    spec = parsed.get("vega_lite_spec")
    if isinstance(spec, dict) and "mark" in spec and "encoding" in spec:
        result["valid_vega_lite"] = True

        # Verify referenced fields exist in the input table schema
        referenced_fields = [
            channel.get("field")
            for channel in spec.get("encoding", {}).values()
            if isinstance(channel, dict) and "field" in channel
        ]
        if referenced_fields and all(f in expected_columns for f in referenced_fields):
            result["columns_grounded"] = True

    return result


if __name__ == "__main__":
    sample_cols = ["date", "revenue", "region"]
    sample_output = json.dumps({
        "chart_type": "line",
        "vega_lite_spec": {
            "$schema": "https://vega.github.io/schema/vega-lite/v5.json",
            "mark": "line",
            "encoding": {
                "x": {"field": "date", "type": "temporal"},
                "y": {"field": "revenue", "type": "quantitative"}
            }
        },
        "rationale": "A line chart clearly tracks revenue trends over time. Missing dates are handled cleanly along the temporal axis."
    })
    print(validate_prediction(sample_output, sample_cols))
