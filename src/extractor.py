import os
import json
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()

EXTRACTION_PROMPT = """
You are analyzing an Instagram Reel analytics screenshot showing the "What impacts your views" page.

Extract the following engagement rate metrics and return them as a JSON object.
If a metric is not visible in the screenshot, use null for that value.

Return ONLY a valid JSON object with no extra text, no markdown, no backticks.

Required fields:
{
    "skip_rate_percent": <float or null>,
    "skip_rate_vs_typical": <"Higher" or "Lower" or null>,
    "share_rate_percent": <float or null>,
    "share_rate_vs_typical": <"Higher" or "Lower" or null>,
    "like_rate_percent": <float or null>,
    "like_rate_vs_typical": <"Higher" or "Lower" or null>,
    "save_rate_percent": <float or null>,
    "save_rate_vs_typical": <"Higher" or "Lower" or null>,
    "repost_rate_percent": <float or null>,
    "repost_rate_vs_typical": <"Higher" or "Lower" or null>,
    "comment_rate_percent": <float or null>,
    "comment_rate_vs_typical": <"Higher" or "Lower" or null>
}
"""


def extract_metrics(image: dict) -> dict:
    """
    Sends a single image to Claude and extracts Instagram metrics.
    Returns a dict with the extracted metrics plus the file name.
    """
    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": [
                    {
                        "type": "image",
                        "source": {
                            "type": "base64",
                            "media_type": image["media_type"],
                            "data": image["data"]
                        }
                    },
                    {
                        "type": "text",
                        "text": EXTRACTION_PROMPT
                    }
                ]
            }
        ]
    )

    raw_text = response.content[0].text.strip()

    try:
        metrics = json.loads(raw_text)
    except json.JSONDecodeError:
        metrics = {"error": "Failed to parse response", "raw": raw_text}

    metrics["file_name"] = image["file_name"]
    return metrics


def extract_from_multiple(images: list[dict]) -> list[dict]:
    """
    Runs extraction on a list of images and returns all results.
    """
    results = []
    for image in images:
        print(f"Extracting metrics from {image['file_name']}...")
        result = extract_metrics(image)
        results.append(result)
    return results