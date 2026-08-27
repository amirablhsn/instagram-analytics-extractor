import json
import sys
from image_loader import get_images_from_folder
from extractor import extract_from_multiple
from aggregator import aggregate_metrics, summarize_dataframe
from recommender import generate_recommendations


def main():
    print("=" * 50)
    print("Instagram Reel Analytics Extractor")
    print("=" * 50)
    print()

    # Step 1: Load images
    print("Loading images from data/input/...")
    try:
        images = get_images_from_folder("../data/input")
        print(f"Found {len(images)} screenshot(s).\n")
    except (FileNotFoundError, ValueError) as e:
        print(f"Error loading images: {e}")
        sys.exit(1)

    # Step 2: Extract metrics from each screenshot
    print("Extracting metrics from screenshots...")
    print("-" * 50)
    results = extract_from_multiple(images)

    # Show raw extracted data
    for result in results:
        print(f"\n{result['file_name']}:")
        print(json.dumps(result, indent=2))

    print()
    print("-" * 50)

    # Step 3: Aggregate into DataFrame
    print("Aggregating metrics across all videos...")
    df = aggregate_metrics(results)
    summary = summarize_dataframe(df)

    print("\nSummary Statistics:")
    print(json.dumps(summary, indent=2))

    # Step 4: Generate recommendations
    print()
    print("-" * 50)
    print("Generating recommendations...\n")
    recommendations = generate_recommendations(summary, results)

    print("=" * 50)
    print("ACTIONABLE RECOMMENDATIONS")
    print("=" * 50)
    print(recommendations)
    print()

    # Step 5: Save results to output
    df.to_csv("../data/output/results.csv", index=False)
    print("-" * 50)
    print("Results saved to data/output/results.csv")


if __name__ == "__main__":
    main()