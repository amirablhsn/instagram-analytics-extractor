import json
from anthropic import Anthropic
from dotenv import load_dotenv

load_dotenv()

client = Anthropic()


def generate_recommendations(summary: dict, raw_results: list[dict]) -> str:
    """
    Takes aggregated metrics and generates actionable recommendations
    using a second Claude API call.
    """

    analysis_prompt = f"""
You are an expert Instagram content strategist analyzing Reel performance data.

Below is aggregated engagement rate data extracted from {len(raw_results)} Instagram Reel(s).

RAW DATA PER VIDEO:
{json.dumps(raw_results, indent=2)}

SUMMARY STATISTICS ACROSS ALL VIDEOS:
{json.dumps(summary, indent=2)}

Based on this data, provide exactly 3-5 specific, actionable recommendations to improve this creator's Instagram Reel performance.

Rules:
- Each recommendation must reference specific numbers from the data
- Focus on the metrics that are underperforming or show inconsistency
- Be direct and practical — tell the creator exactly what to do
- Format your response as a numbered list
- Do not add any introduction or conclusion, just the numbered recommendations
"""

    response = client.messages.create(
        model="claude-sonnet-4-6",
        max_tokens=1000,
        messages=[
            {
                "role": "user",
                "content": analysis_prompt
            }
        ]
    )

    return response.content[0].text.strip()