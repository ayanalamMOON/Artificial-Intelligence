"""
Visualization module for sentiment analysis results
Creates charts and word clouds from analysis data
"""

import pandas as pd
import matplotlib.pyplot as plt
from pathlib import Path
from typing import Dict, List
import json


class SentimentVisualizer:
    """Create visualizations for sentiment analysis results"""

    def __init__(self, output_dir: str = "results"):
        """
        Initialize visualizer

        Args:
            output_dir: Directory to save visualizations
        """
        self.output_dir = Path(output_dir)
        self.output_dir.mkdir(exist_ok=True)

        # Set style
        plt.style.use('seaborn-v0_8-darkgrid')

    def plot_sentiment_distribution(self, stats: Dict, filename: str = "sentiment_distribution.png"):
        """
        Create pie chart of sentiment distribution

        Args:
            stats: Statistics dictionary
            filename: Output filename
        """
        fig, ax = plt.subplots(figsize=(10, 6))

        labels = ['Positive', 'Negative']
        sizes = [stats['positive_count'], stats['negative_count']]
        colors = ['#2ecc71', '#e74c3c']
        explode = (0.05, 0.05)

        ax.pie(sizes, explode=explode, labels=labels, colors=colors,
               autopct='%1.1f%%', shadow=True, startangle=90)
        ax.axis('equal')

        plt.title(f'Sentiment Distribution\\n{stats["total_comments"]} Comments',
                  fontsize=14, fontweight='bold')

        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()

        return str(output_path)

    def plot_emotion_distribution(self, stats: Dict, filename: str = "emotion_distribution.png"):
        """
        Create bar chart of emotion distribution

        Args:
            stats: Statistics dictionary
            filename: Output filename
        """
        if not stats.get('emotion_distribution'):
            return None

        emotions = stats['emotion_distribution']
        sorted_emotions = sorted(emotions.items(), key=lambda x: x[1], reverse=True)

        labels = [e[0].capitalize() for e in sorted_emotions]
        counts = [e[1] for e in sorted_emotions]

        fig, ax = plt.subplots(figsize=(12, 6))

        colors = plt.cm.Set3(range(len(labels)))
        bars = ax.bar(labels, counts, color=colors, edgecolor='black', linewidth=1.2)

        ax.set_xlabel('Emotion', fontsize=12, fontweight='bold')
        ax.set_ylabel('Count', fontsize=12, fontweight='bold')
        ax.set_title('Emotion Distribution in Comments', fontsize=14, fontweight='bold')
        ax.grid(axis='y', alpha=0.3)

        # Add value labels on bars
        for bar in bars:
            height = bar.get_height()
            ax.text(bar.get_x() + bar.get_width()/2., height,
                   f'{int(height)}',
                   ha='center', va='bottom', fontsize=10)

        plt.xticks(rotation=45, ha='right')
        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()

        return str(output_path)

    def plot_top_keywords(self, stats: Dict, filename: str = "top_keywords.png"):
        """
        Create horizontal bar chart of top keywords

        Args:
            stats: Statistics dictionary
            filename: Output filename
        """
        if not stats.get('top_keywords'):
            return None

        keywords = stats['top_keywords'][:15]
        words = [k[0] for k in keywords]
        counts = [k[1] for k in keywords]

        fig, ax = plt.subplots(figsize=(10, 8))

        colors = plt.cm.viridis(range(len(words)))
        bars = ax.barh(words, counts, color=colors, edgecolor='black', linewidth=1)

        ax.set_xlabel('Frequency', fontsize=12, fontweight='bold')
        ax.set_ylabel('Keywords', fontsize=12, fontweight='bold')
        ax.set_title('Top 15 Keywords in Comments', fontsize=14, fontweight='bold')
        ax.grid(axis='x', alpha=0.3)
        ax.invert_yaxis()

        # Add value labels
        for i, (bar, count) in enumerate(zip(bars, counts)):
            ax.text(count + max(counts)*0.01, i, f'{count}',
                   va='center', fontsize=9)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()

        return str(output_path)

    def plot_sentiment_timeline(self, df: pd.DataFrame, filename: str = "sentiment_timeline.png"):
        """
        Create timeline of sentiment trends

        Args:
            df: DataFrame with analysis results
            filename: Output filename
        """
        if df.empty:
            return None

        # Create sentiment score column (-1 for negative, +1 for positive)
        df_copy = df.copy()
        df_copy['sentiment_value'] = df_copy['sentiment'].map({
            'POSITIVE': 1,
            'NEGATIVE': -1,
            'NEUTRAL': 0
        }).fillna(0)

        # Calculate rolling average (window of 20 comments)
        window = min(20, len(df_copy) // 5) if len(df_copy) > 5 else 1
        df_copy['rolling_avg'] = df_copy['sentiment_value'].rolling(window=window, center=True).mean()

        fig, ax = plt.subplots(figsize=(14, 6))

        # Plot individual points
        colors = df_copy['sentiment'].map({
            'POSITIVE': '#2ecc71',
            'NEGATIVE': '#e74c3c',
            'NEUTRAL': '#95a5a6'
        })
        ax.scatter(range(len(df_copy)), df_copy['sentiment_value'],
                  c=colors, alpha=0.3, s=30, label='Individual Comments')

        # Plot rolling average
        ax.plot(range(len(df_copy)), df_copy['rolling_avg'],
               color='#3498db', linewidth=2.5, label=f'Trend (rolling avg, window={window})')

        ax.axhline(y=0, color='black', linestyle='--', linewidth=1, alpha=0.5)
        ax.set_xlabel('Comment Number (Chronological)', fontsize=12, fontweight='bold')
        ax.set_ylabel('Sentiment', fontsize=12, fontweight='bold')
        ax.set_title('Sentiment Trend Over Time', fontsize=14, fontweight='bold')
        ax.set_ylim(-1.2, 1.2)
        ax.grid(alpha=0.3)
        ax.legend(loc='best')

        # Add annotations
        ax.text(0.02, 0.98, 'Positive', transform=ax.transAxes,
               fontsize=10, verticalalignment='top', color='#2ecc71', fontweight='bold')
        ax.text(0.02, 0.02, 'Negative', transform=ax.transAxes,
               fontsize=10, verticalalignment='bottom', color='#e74c3c', fontweight='bold')

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()

        return str(output_path)

    def plot_confidence_distribution(self, df: pd.DataFrame, filename: str = "confidence_distribution.png"):
        """
        Create histogram of confidence scores

        Args:
            df: DataFrame with analysis results
            filename: Output filename
        """
        if df.empty or 'confidence' not in df.columns:
            return None

        fig, (ax1, ax2) = plt.subplots(1, 2, figsize=(14, 5))

        # Overall confidence distribution
        ax1.hist(df['confidence'], bins=30, color='#3498db', edgecolor='black', alpha=0.7)
        ax1.set_xlabel('Confidence Score', fontsize=12, fontweight='bold')
        ax1.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax1.set_title('Overall Confidence Distribution', fontsize=13, fontweight='bold')
        ax1.grid(alpha=0.3)
        ax1.axvline(df['confidence'].mean(), color='red', linestyle='--',
                   linewidth=2, label=f'Mean: {df["confidence"].mean():.3f}')
        ax1.legend()

        # Confidence by sentiment
        pos_conf = df[df['sentiment'] == 'POSITIVE']['confidence']
        neg_conf = df[df['sentiment'] == 'NEGATIVE']['confidence']

        ax2.hist([pos_conf, neg_conf], bins=20, label=['Positive', 'Negative'],
                color=['#2ecc71', '#e74c3c'], edgecolor='black', alpha=0.7)
        ax2.set_xlabel('Confidence Score', fontsize=12, fontweight='bold')
        ax2.set_ylabel('Frequency', fontsize=12, fontweight='bold')
        ax2.set_title('Confidence by Sentiment', fontsize=13, fontweight='bold')
        ax2.legend()
        ax2.grid(alpha=0.3)

        plt.tight_layout()

        output_path = self.output_dir / filename
        plt.savefig(output_path, dpi=300, bbox_inches='tight')
        plt.close()

        return str(output_path)

    def create_all_visualizations(self, df: pd.DataFrame, stats: Dict, base_filename: str = ""):
        """
        Create all available visualizations

        Args:
            df: DataFrame with analysis results
            stats: Statistics dictionary
            base_filename: Base name for output files

        Returns:
            Dictionary of created visualization paths
        """
        created = {}

        prefix = f"{base_filename}_" if base_filename else ""

        print("\nGenerating visualizations...")

        # Sentiment distribution
        path = self.plot_sentiment_distribution(stats, f"{prefix}sentiment_dist.png")
        if path:
            created['sentiment_distribution'] = path
            print(f"  Created: {path}")

        # Emotion distribution
        path = self.plot_emotion_distribution(stats, f"{prefix}emotion_dist.png")
        if path:
            created['emotion_distribution'] = path
            print(f"  Created: {path}")

        # Top keywords
        path = self.plot_top_keywords(stats, f"{prefix}keywords.png")
        if path:
            created['keywords'] = path
            print(f"  Created: {path}")

        # Timeline
        path = self.plot_sentiment_timeline(df, f"{prefix}timeline.png")
        if path:
            created['timeline'] = path
            print(f"  Created: {path}")

        # Confidence distribution
        path = self.plot_confidence_distribution(df, f"{prefix}confidence.png")
        if path:
            created['confidence'] = path
            print(f"  Created: {path}")

        return created


if __name__ == "__main__":
    # Example usage
    print("Visualization module loaded successfully!")
