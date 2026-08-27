import pandas as pd


def aggregate_metrics(results: list[dict]) -> pd.DataFrame:
    """
    Takes a list of extracted metric dicts and combines them into a DataFrame.
    """
    rows = []

    for result in results:
        row = {
            "file_name": result.get("file_name", "unknown"),
            "skip_rate_percent": result.get("skip_rate_percent"),
            "skip_rate_vs_typical": result.get("skip_rate_vs_typical"),
            "share_rate_percent": result.get("share_rate_percent"),
            "share_rate_vs_typical": result.get("share_rate_vs_typical"),
            "like_rate_percent": result.get("like_rate_percent"),
            "like_rate_vs_typical": result.get("like_rate_vs_typical"),
            "save_rate_percent": result.get("save_rate_percent"),
            "save_rate_vs_typical": result.get("save_rate_vs_typical"),
            "repost_rate_percent": result.get("repost_rate_percent"),
            "repost_rate_vs_typical": result.get("repost_rate_vs_typical"),
            "comment_rate_percent": result.get("comment_rate_percent"),
            "comment_rate_vs_typical": result.get("comment_rate_vs_typical"),
        }
        rows.append(row)

    df = pd.DataFrame(rows)
    return df


def summarize_dataframe(df: pd.DataFrame) -> dict:
    """
    Computes summary statistics across all videos for numeric columns.
    Returns a dict of averages and patterns.
    """
    numeric_cols = [
        "skip_rate_percent",
        "share_rate_percent",
        "like_rate_percent",
        "save_rate_percent",
        "repost_rate_percent",
        "comment_rate_percent"
    ]

    summary = {}

    for col in numeric_cols:
        if col in df.columns:
            values = df[col].dropna()
            if len(values) > 0:
                summary[f"{col}_avg"] = round(values.mean(), 2)
                summary[f"{col}_max"] = round(values.max(), 2)
                summary[f"{col}_min"] = round(values.min(), 2)

    # Count how many videos were Higher vs Lower for each rate
    comparison_cols = [
        "skip_rate_vs_typical",
        "share_rate_vs_typical",
        "like_rate_vs_typical",
        "save_rate_vs_typical",
        "repost_rate_vs_typical",
        "comment_rate_vs_typical"
    ]

    for col in comparison_cols:
        if col in df.columns:
            counts = df[col].value_counts().to_dict()
            summary[f"{col}_counts"] = counts

    return summary