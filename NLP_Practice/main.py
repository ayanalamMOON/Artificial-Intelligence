"""
YouTube Sentiment Analysis
Main script to fetch YouTube comments and analyze their sentiment
"""

import argparse
import json
from datetime import datetime
from pathlib import Path
from youtube_fetcher import YouTubeFetcher
from sentiment_analyzer import SentimentAnalyzer
from visualization import SentimentVisualizer
import pandas as pd


def save_results(df: pd.DataFrame, stats: dict, video_url: str, output_dir: str = "results"):
    """
    Save analysis results to files

    Args:
        df: DataFrame with analysis results
        stats: Summary statistics dictionary
        video_url: YouTube video URL
        output_dir: Directory to save results
    """
    # Create output directory
    output_path = Path(output_dir)
    output_path.mkdir(exist_ok=True)

    # Generate filename with timestamp
    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
    base_filename = f"sentiment_analysis_{timestamp}"

    # Save CSV
    csv_file = output_path / f"{base_filename}.csv"
    df.to_csv(csv_file, index=False)
    print(f"Saved detailed results to: {csv_file}")

    # Save summary as JSON
    summary = {
        'video_url': video_url,
        'analysis_date': datetime.now().isoformat(),
        'statistics': stats
    }

    json_file = output_path / f"{base_filename}_summary.json"
    with open(json_file, 'w', encoding='utf-8') as f:
        json.dump(summary, f, indent=2, ensure_ascii=False)
    print(f"Saved summary to: {json_file}")


def print_summary(stats: dict):
    """
    Print formatted summary statistics

    Args:
        stats: Summary statistics dictionary
    """
    print("\n" + "="*60)
    print("SENTIMENT ANALYSIS SUMMARY")
    print("="*60)

    print(f"\nTotal Comments Analyzed: {stats['total_comments']}")
    print(f"\nPositive: {stats['positive_count']} ({stats['positive_percentage']}%)")
    print(f"Negative: {stats['negative_count']} ({stats['negative_percentage']}%)")

    print(f"\nOverall Audience Sentiment: {stats['overall_sentiment']}")
    print(f"Sentiment Score: {stats['sentiment_score']:.4f} (range: -1 to +1)")
    print(f"\nAverage Confidence: {stats['average_confidence']}")

    # Emotion distribution
    if stats.get('emotion_distribution'):
        print("\n" + "-"*60)
        print("EMOTION ANALYSIS")
        print("-"*60)
        print(f"\nDominant Emotion: {stats['dominant_emotion'].upper()}")
        print("\nEmotion Distribution:")
        for emotion, count in sorted(stats['emotion_distribution'].items(), key=lambda x: x[1], reverse=True):
            percentage = (count / stats['total_comments']) * 100
            print(f"  {emotion.capitalize()}: {count} ({percentage:.1f}%)")

    # Text statistics
    if stats.get('avg_text_length'):
        print("\n" + "-"*60)
        print("TEXT STATISTICS")
        print("-"*60)
        print(f"\nAverage Comment Length: {stats['avg_text_length']:.0f} characters")
        print(f"Average Word Count: {stats['avg_word_count']:.1f} words")

    # Engagement metrics
    if stats.get('total_likes') is not None:
        print("\n" + "-"*60)
        print("ENGAGEMENT METRICS")
        print("-"*60)
        print(f"\nTotal Likes: {stats['total_likes']:,}")
        print(f"Average Likes per Comment: {stats['avg_likes']:.2f}")
        if stats.get('most_liked_comment'):
            mlc = stats['most_liked_comment']
            print(f"\nMost Liked Comment ({mlc['likes']} likes, {mlc['sentiment']}):")
            print(f"   \"{mlc['text'][:100]}...\"")

    # Top keywords
    if stats.get('top_keywords'):
        print("\n" + "-"*60)
        print("TOP KEYWORDS")
        print("-"*60)
        keywords_str = ", ".join([f"{word} ({count})" for word, count in stats['top_keywords'][:10]])
        print(f"\n{keywords_str}")

    # Toxicity analysis
    if stats.get('toxic_count') is not None:
        print("\n" + "-"*60)
        print("TOXICITY ANALYSIS")
        print("-"*60)
        print(f"\nToxic Comments: {stats['toxic_count']} ({stats['toxic_percentage']}%)")
        print(f"Average Toxicity Score: {stats['avg_toxicity_score']:.4f}")

        if stats.get('toxicity_breakdown'):
            print("\nToxicity Breakdown (avg scores):")
            for category, score in stats['toxicity_breakdown'].items():
                print(f"  {category.replace('_', ' ').title()}: {score:.4f}")

        if stats.get('most_toxic_comment'):
            mtc = stats['most_toxic_comment']
            print(f"\nMost Toxic Comment (score: {mtc['toxicity']:.4f}, {mtc['sentiment']}):")
            print(f"   \"{mtc['text'][:100]}...\"")

    # Confidence distribution
    if stats.get('confidence_distribution'):
        print("\n" + "-"*60)
        print("CONFIDENCE DISTRIBUTION")
        print("-"*60)
        cd = stats['confidence_distribution']
        print(f"\nHigh Confidence (>0.95): {cd['high_confidence']} ({cd['high_confidence_pct']}%)")
        print(f"Medium Confidence (0.75-0.95): {cd['medium_confidence']} ({cd['medium_confidence_pct']}%)")
        print(f"Low Confidence (<0.75): {cd['low_confidence']} ({cd['low_confidence_pct']}%)")

    # Engagement patterns
    if stats.get('engagement_patterns'):
        print("\n" + "-"*60)
        print("ENGAGEMENT PATTERNS")
        print("-"*60)
        ep = stats['engagement_patterns']
        print(f"\nAverage Likes on Positive Comments: {ep['positive_avg_likes']:.2f}")
        print(f"Average Likes on Negative Comments: {ep['negative_avg_likes']:.2f}")

    # Example comments
    print("\n" + "-"*60)
    print("EXAMPLE COMMENTS")
    print("-"*60)

    if stats.get('most_positive'):
        print(f"\nMost Positive Comment (confidence: {stats['most_positive']['confidence']})")
        print(f"   \"{stats['most_positive']['text'][:100]}...\"")

    if stats.get('most_negative'):
        print(f"\nMost Negative Comment (confidence: {stats['most_negative']['confidence']})")
        print(f"   \"{stats['most_negative']['text'][:100]}...\"")

    # Show top 3 from each category if available
    if stats.get('top_5_positive') and len(stats['top_5_positive']) > 0:
        print(f"\nTop 3 Positive Comments:")
        for i, comment in enumerate(stats['top_5_positive'][:3], 1):
            print(f"  {i}. (conf: {comment['confidence']:.4f}) \"{comment['text'][:80]}...\"")

    if stats.get('top_5_negative') and len(stats['top_5_negative']) > 0:
        print(f"\nTop 3 Negative Comments:")
        for i, comment in enumerate(stats['top_5_negative'][:3], 1):
            print(f"  {i}. (conf: {comment['confidence']:.4f}) \"{comment['text'][:80]}...\"")

    if stats.get('top_5_toxic') and len(stats['top_5_toxic']) > 0:
        print(f"\nTop 3 Toxic Comments:")
        for i, comment in enumerate(stats['top_5_toxic'][:3], 1):
            print(f"  {i}. (score: {comment['toxicity']:.4f}) \"{comment['text'][:80]}...\"")

    if stats.get('top_5_engaging') and len(stats['top_5_engaging']) > 0:
        print(f"\nTop 3 Most Engaging Comments (by likes):")
        for i, comment in enumerate(stats['top_5_engaging'][:3], 1):
            print(f"  {i}. ({comment['likes']} likes, {comment['sentiment']}) \"{comment['text'][:80]}...\"")

    print("\n" + "="*60)


def main():
    """Main function to run sentiment analysis"""

    parser = argparse.ArgumentParser(
        description="Analyze sentiment of YouTube video comments"
    )
    parser.add_argument(
        'video_url',
        help='YouTube video URL'
    )
    parser.add_argument(
        '-n', '--max-comments',
        type=int,
        default=200,
        help='Maximum number of comments to analyze (default: 200)'
    )
    parser.add_argument(
        '-o', '--output-dir',
        default='results',
        help='Output directory for results (default: results)'
    )
    parser.add_argument(
        '--use-api',
        action='store_true',
        help='Use YouTube API instead of yt-dlp (requires API key in .env)'
    )
    parser.add_argument(
        '--no-save',
        action='store_true',
        help='Don\'t save results to files'
    )
    parser.add_argument(
        '--no-emotions',
        action='store_true',
        help='Disable emotion detection (faster processing)'
    )
    parser.add_argument(
        '--no-toxicity',
        action='store_true',
        help='Disable toxicity detection (faster processing)'
    )
    parser.add_argument(
        '--visualize',
        action='store_true',
        help='Generate visualization charts and graphs'
    )

    args = parser.parse_args()

    print("YouTube Sentiment Analysis")
    print("="*60)

    # Step 1: Fetch video metadata and comments
    print(f"\nFetching data from: {args.video_url}")
    fetcher = YouTubeFetcher()

    # Get metadata
    metadata = fetcher.get_video_metadata(args.video_url)
    if metadata:
        print(f"\nVideo: {metadata['title']}")
        print(f"   Channel: {metadata['channel']}")
        print(f"   Views: {metadata['views']:,}")

    # Get comments
    print(f"\nFetching up to {args.max_comments} comments...")

    if args.use_api:
        video_id = fetcher.extract_video_id(args.video_url)
        comments = fetcher.get_comments_api(video_id, args.max_comments)
    else:
        comments = fetcher.get_comments_ytdlp(args.video_url, args.max_comments)

    if not comments:
        print("No comments found. Try a different video or enable comments.")
        return

    # Filter out comments with empty text
    valid_comments = [c for c in comments if c.get('text', '').strip()]

    print(f"Fetched {len(comments)} comments ({len(valid_comments)} with valid text)")

    # Step 2: Analyze sentiment
    print(f"\nAnalyzing sentiment with DistilBERT...")
    analyzer = SentimentAnalyzer(enable_emotions=not args.no_emotions,
                                 enable_toxicity=not args.no_toxicity)

    results_df = analyzer.analyze_comments(valid_comments)
    stats = analyzer.get_summary_stats(results_df)

    # Step 3: Display results
    print_summary(stats)

    # Step 4: Generate visualizations
    if args.visualize:
        visualizer = SentimentVisualizer(args.output_dir)
        timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
        viz_paths = visualizer.create_all_visualizations(
            results_df, stats, base_filename=f"viz_{timestamp}"
        )

    # Step 5: Save results
    if not args.no_save:
        print(f"\nSaving results...")
        save_results(results_df, stats, args.video_url, args.output_dir)

    print("\nAnalysis complete!")


if __name__ == "__main__":
    main()
