# Instagram Reel Analytics Extractor

An AI-powered analytics pipeline that extracts engagement metrics from Instagram Reel screenshots and generates actionable content recommendations using the Claude API.

---

## What It Does

Most creators look at their Instagram analytics in isolation — one video at a time. This tool lets you upload screenshots from multiple Reels and get a cross-video pattern analysis with specific, data-driven recommendations to improve performance.

**Input:** 1–5 screenshots of the "What impacts your views" page from Instagram Reel insights

**Output:** Extracted metrics per video, aggregated summary statistics, and 3–5 actionable recommendations

---

## How It Works

This project follows the applied AI engineering model used at big companies, using a prebuilt foundation model (Anthropic's Claude) as the inference layer, with a custom data pipeline built around it.