"""
Sentiment Analysis Model
Uses DistilBERT (a smaller, faster version of BERT) for sentiment analysis
"""

import torch
from transformers import (
    AutoTokenizer,
    AutoModelForSequenceClassification,
    pipeline
)
from typing import List, Dict, Union
import pandas as pd
from tqdm import tqdm
from collections import Counter
import re

try:
    from detoxify import Detoxify
    DETOXIFY_AVAILABLE = True
except ImportError:
    DETOXIFY_AVAILABLE = False


class SentimentAnalyzer:
    """
    Lightweight sentiment analysis using pre-trained DistilBERT
    No training needed - uses a model already fine-tuned for sentiment analysis
    """

    def __init__(self, model_name: str = "distilbert-base-uncased-finetuned-sst-2-english",
                 enable_emotions: bool = True, enable_toxicity: bool = True):
        """
        Initialize sentiment analyzer

        Args:
            model_name: Hugging Face model name (default is DistilBERT fine-tuned on SST-2)
                       This is a small, fast model perfect for sentiment analysis
            enable_emotions: Whether to enable emotion detection (default: True)
            enable_toxicity: Whether to enable toxicity detection (default: True)
        """
        print(f"Loading model: {model_name}")

        # Set device (GPU if available, otherwise CPU)
        self.device = 0 if torch.cuda.is_available() else -1
        device_name = "GPU" if self.device == 0 else "CPU"
        print(f"Using device: {device_name}")

        # Create sentiment analysis pipeline
        self.sentiment_pipeline = pipeline(
            "sentiment-analysis",
            model=model_name,
            device=self.device,
            truncation=True,
            max_length=512
        )

        # Create emotion detection pipeline
        self.emotion_pipeline = None
        self.enable_emotions = enable_emotions
        if enable_emotions:
            try:
                print("Loading emotion detection model...")
                self.emotion_pipeline = pipeline(
                    "text-classification",
                    model="j-hartmann/emotion-english-distilroberta-base",
                    device=self.device,
                    truncation=True,
                    max_length=512,
                    top_k=1
                )
                print("Emotion model loaded!")
            except Exception as e:
                print(f"Warning: Could not load emotion model: {e}")
                self.enable_emotions = False

        # Create toxicity detection model
        self.toxicity_model = None
        self.enable_toxicity = enable_toxicity and DETOXIFY_AVAILABLE
        if enable_toxicity:
            if DETOXIFY_AVAILABLE:
                try:
                    print("Loading toxicity detection model...")
                    self.toxicity_model = Detoxify('original')
                    print("Toxicity model loaded!")
                except Exception as e:
                    print(f"Warning: Could not load toxicity model: {e}")
                    self.enable_toxicity = False
            else:
                print("Warning: detoxify library not installed. Toxicity detection disabled.")
                self.enable_toxicity = False

        print("Model loaded successfully!")

    def analyze_text(self, text: str) -> Dict[str, Union[str, float]]:
        """
        Analyze sentiment of a single text

        Args:
            text: Input text to analyze

        Returns:
            Dictionary with label (POSITIVE/NEGATIVE) and score (confidence)
        """
        if not text or not text.strip():
            return {'label': 'NEUTRAL', 'score': 0.0}

        try:
            result = self.sentiment_pipeline(text[:512])[0]  # Limit to 512 chars
            return {
                'label': result['label'],
                'score': round(result['score'], 4)
            }
        except Exception as e:
            print(f"Error analyzing text: {e}")
            return {'label': 'ERROR', 'score': 0.0}

    def detect_emotions(self, texts: List[str], batch_size: int = 8) -> List[Dict]:
        """
        Detect emotions in texts (joy, anger, sadness, fear, etc.)

        Args:
            texts: List of texts to analyze
            batch_size: Number of texts to process at once

        Returns:
            List of emotion results
        """
        if not self.enable_emotions or not self.emotion_pipeline:
            return [{'emotion': 'N/A', 'emotion_score': 0.0}] * len(texts)

        results = []
        processed_texts = [text[:512] if text and text.strip() else "" for text in texts]

        for i in tqdm(range(0, len(processed_texts), batch_size), desc="Detecting emotions"):
            batch = processed_texts[i:i + batch_size]
            non_empty = [text for text in batch if text]

            if not non_empty:
                results.extend([{'emotion': 'neutral', 'emotion_score': 0.0}] * len(batch))
                continue

            try:
                batch_results = self.emotion_pipeline(non_empty)
                result_iter = iter(batch_results)

                for text in batch:
                    if text:
                        r = next(result_iter)[0]  # top_k=1, so get first result
                        results.append({
                            'emotion': r['label'],
                            'emotion_score': round(r['score'], 4)
                        })
                    else:
                        results.append({'emotion': 'neutral', 'emotion_score': 0.0})
            except Exception as e:
                print(f"Error detecting emotions: {e}")
                results.extend([{'emotion': 'error', 'emotion_score': 0.0}] * len(batch))

        return results

    def extract_keywords(self, texts: List[str], top_n: int = 20) -> List[tuple]:
        """
        Extract most common keywords from texts

        Args:
            texts: List of texts
            top_n: Number of top keywords to return

        Returns:
            List of (word, count) tuples
        """
        # Common stop words to filter out
        stop_words = {'the', 'a', 'an', 'and', 'or', 'but', 'in', 'on', 'at', 'to', 'for',
                      'of', 'with', 'by', 'from', 'is', 'was', 'are', 'been', 'be', 'have',
                      'has', 'had', 'do', 'does', 'did', 'will', 'would', 'could', 'should',
                      'may', 'might', 'can', 'this', 'that', 'these', 'those', 'i', 'you',
                      'he', 'she', 'it', 'we', 'they', 'what', 'which', 'who', 'when', 'where',
                      'why', 'how', 'all', 'each', 'every', 'both', 'few', 'more', 'most',
                      'other', 'some', 'such', 'no', 'nor', 'not', 'only', 'own', 'same',
                      'so', 'than', 'too', 'very', 'just', 'dont', 'im', 'ive', 'youre'}

        all_words = []
        for text in texts:
            if text and isinstance(text, str):
                # Extract words (lowercase, alphanumeric only)
                words = re.findall(r'\b[a-z]+\b', text.lower())
                # Filter stop words and short words
                words = [w for w in words if w not in stop_words and len(w) > 2]
                all_words.extend(words)

        # Count and return top N
        return Counter(all_words).most_common(top_n)

    def detect_toxicity(self, texts: List[str], batch_size: int = 32) -> List[Dict]:
        """
        Detect toxicity in texts (toxic, severe_toxic, obscene, threat, insult, identity_hate)

        Args:
            texts: List of texts to analyze
            batch_size: Number of texts to process at once

        Returns:
            List of toxicity results with scores for each category
        """
        if not self.enable_toxicity or not self.toxicity_model:
            return [{'is_toxic': False, 'toxicity': 0.0, 'severe_toxicity': 0.0,
                    'obscene': 0.0, 'threat': 0.0, 'insult': 0.0, 'identity_hate': 0.0}] * len(texts)

        results = []
        processed_texts = [text[:512] if text and text.strip() else "" for text in texts]

        # Process in batches
        for i in tqdm(range(0, len(processed_texts), batch_size), desc="Detecting toxicity"):
            batch = processed_texts[i:i + batch_size]
            non_empty = [text for text in batch if text]

            if not non_empty:
                results.extend([{'is_toxic': False, 'toxicity': 0.0, 'severe_toxicity': 0.0,
                               'obscene': 0.0, 'threat': 0.0, 'insult': 0.0, 'identity_hate': 0.0}] * len(batch))
                continue

            try:
                # Detoxify returns dict with scores for each text
                batch_results = self.toxicity_model.predict(non_empty)
                result_idx = 0

                for text in batch:
                    if text:
                        # Extract scores for this text
                        # Note: 'identity_hate' might be 'identity_attack' in some models
                        result = {
                            'toxicity': round(float(batch_results['toxicity'][result_idx]), 4),
                            'severe_toxicity': round(float(batch_results['severe_toxicity'][result_idx]), 4),
                            'obscene': round(float(batch_results['obscene'][result_idx]), 4),
                            'threat': round(float(batch_results['threat'][result_idx]), 4),
                            'insult': round(float(batch_results['insult'][result_idx]), 4),
                        }
                        # Handle different key names for identity hate
                        if 'identity_attack' in batch_results:
                            result['identity_hate'] = round(float(batch_results['identity_attack'][result_idx]), 4)
                        elif 'identity_hate' in batch_results:
                            result['identity_hate'] = round(float(batch_results['identity_hate'][result_idx]), 4)
                        else:
                            result['identity_hate'] = 0.0

                        # Mark as toxic if any category exceeds threshold
                        result['is_toxic'] = result['toxicity'] > 0.5
                        results.append(result)
                        result_idx += 1
                    else:
                        results.append({'is_toxic': False, 'toxicity': 0.0, 'severe_toxicity': 0.0,
                                      'obscene': 0.0, 'threat': 0.0, 'insult': 0.0, 'identity_hate': 0.0})

            except Exception as e:
                print(f"Error detecting toxicity: {e}")
                results.extend([{'is_toxic': False, 'toxicity': 0.0, 'severe_toxicity': 0.0,
                               'obscene': 0.0, 'threat': 0.0, 'insult': 0.0, 'identity_hate': 0.0}] * len(batch))

        return results

    def analyze_batch(self, texts: List[str], batch_size: int = 8) -> List[Dict]:
        """
        Analyze sentiment of multiple texts (faster than one-by-one)

        Args:
            texts: List of texts to analyze
            batch_size: Number of texts to process at once

        Returns:
            List of dictionaries with sentiment results
        """
        results = []

        # Prepare texts - truncate to 512 chars, keep empty as empty
        processed_texts = []
        for text in texts:
            if text and isinstance(text, str) and text.strip():
                processed_texts.append(text[:512])
            else:
                processed_texts.append("")

        # Process in batches with progress bar
        for i in tqdm(range(0, len(processed_texts), batch_size), desc="Analyzing sentiment"):
            batch = processed_texts[i:i + batch_size]

            # Filter out empty strings for processing, but track indices
            batch_with_indices = [(idx, text) for idx, text in enumerate(batch) if text]

            if not batch_with_indices:
                # All empty in this batch
                results.extend([{'label': 'NEUTRAL', 'score': 0.0}] * len(batch))
                continue

            # Extract just the texts for processing
            non_empty_texts = [text for _, text in batch_with_indices]

            try:
                batch_results = self.sentiment_pipeline(non_empty_texts)

                # Map results back to original batch positions
                result_iter = iter(batch_results)
                batch_final_results = []

                for j, text in enumerate(batch):
                    if text:  # Non-empty text
                        r = next(result_iter)
                        batch_final_results.append({
                            'label': r['label'],
                            'score': round(r['score'], 4)
                        })
                    else:  # Empty text
                        batch_final_results.append({'label': 'NEUTRAL', 'score': 0.0})

                results.extend(batch_final_results)

            except Exception as e:
                print(f"Error processing batch: {e}")
                # Add error results for this batch
                results.extend([{'label': 'ERROR', 'score': 0.0}] * len(batch))

        return results

    def analyze_comments(self, comments: List[Dict]) -> pd.DataFrame:
        """
        Analyze sentiment of YouTube comments

        Args:
            comments: List of comment dictionaries with 'text' field

        Returns:
            DataFrame with comments and sentiment analysis results
        """
        if not comments:
            return pd.DataFrame()

        # Extract text from comments
        texts = [comment.get('text', '') for comment in comments]

        # Analyze sentiment
        sentiments = self.analyze_batch(texts)

        # Detect emotions
        emotions = self.detect_emotions(texts) if self.enable_emotions else []

        # Detect toxicity
        toxicity = self.detect_toxicity(texts) if self.enable_toxicity else []

        # Create DataFrame
        df = pd.DataFrame(comments)
        df['sentiment'] = [s['label'] for s in sentiments]
        df['confidence'] = [s['score'] for s in sentiments]

        # Add emotions if available
        if emotions:
            df['emotion'] = [e['emotion'] for e in emotions]
            df['emotion_score'] = [e['emotion_score'] for e in emotions]

        # Add toxicity if available
        if toxicity:
            df['is_toxic'] = [t['is_toxic'] for t in toxicity]
            df['toxicity'] = [t['toxicity'] for t in toxicity]
            df['severe_toxicity'] = [t['severe_toxicity'] for t in toxicity]
            df['obscene'] = [t['obscene'] for t in toxicity]
            df['threat'] = [t['threat'] for t in toxicity]
            df['insult'] = [t['insult'] for t in toxicity]
            df['identity_hate'] = [t['identity_hate'] for t in toxicity]

        # Add text length
        df['text_length'] = df['text'].apply(lambda x: len(x) if x else 0)
        df['word_count'] = df['text'].apply(lambda x: len(x.split()) if x else 0)

        return df

    def get_summary_stats(self, df: pd.DataFrame) -> Dict:
        """
        Get summary statistics of sentiment analysis

        Args:
            df: DataFrame with sentiment analysis results

        Returns:
            Dictionary with summary statistics
        """
        if df.empty:
            return {}

        total = len(df)
        positive = len(df[df['sentiment'] == 'POSITIVE'])
        negative = len(df[df['sentiment'] == 'NEGATIVE'])

        # Calculate overall sentiment
        positive_pct = (positive / total) * 100
        negative_pct = (negative / total) * 100

        # Determine overall sentiment based on majority and strength
        if positive_pct > negative_pct:
            if positive_pct >= 70:
                overall_sentiment = 'STRONGLY POSITIVE'
            elif positive_pct >= 60:
                overall_sentiment = 'POSITIVE'
            else:
                overall_sentiment = 'SLIGHTLY POSITIVE'
        elif negative_pct > positive_pct:
            if negative_pct >= 70:
                overall_sentiment = 'STRONGLY NEGATIVE'
            elif negative_pct >= 60:
                overall_sentiment = 'NEGATIVE'
            else:
                overall_sentiment = 'SLIGHTLY NEGATIVE'
        else:
            overall_sentiment = 'NEUTRAL'

        # Calculate sentiment score (-1 to +1)
        # Positive sentiment gets positive score, negative gets negative score
        positive_avg_conf = df[df['sentiment'] == 'POSITIVE']['confidence'].mean() if positive > 0 else 0
        negative_avg_conf = df[df['sentiment'] == 'NEGATIVE']['confidence'].mean() if negative > 0 else 0

        sentiment_score = (positive / total * positive_avg_conf) - (negative / total * negative_avg_conf)
        sentiment_score = round(sentiment_score, 4)

        stats = {
            'total_comments': total,
            'positive_count': positive,
            'negative_count': negative,
            'positive_percentage': round(positive_pct, 2),
            'negative_percentage': round(negative_pct, 2),
            'overall_sentiment': overall_sentiment,
            'sentiment_score': sentiment_score,
            'average_confidence': round(df['confidence'].mean(), 4),
            'most_positive': df.nlargest(1, 'confidence')[['text', 'confidence']].to_dict('records')[0] if not df.empty else None,
            'most_negative': df.nsmallest(1, 'confidence')[['text', 'confidence']].to_dict('records')[0] if not df.empty else None
        }

        # Add top N positive comments
        top_positive_df = df[df['sentiment'] == 'POSITIVE'].nlargest(5, 'confidence')
        stats['top_5_positive'] = top_positive_df[['text', 'confidence', 'author']].to_dict('records') if len(top_positive_df) > 0 else []

        # Add top N negative comments
        top_negative_df = df[df['sentiment'] == 'NEGATIVE'].nlargest(5, 'confidence')
        stats['top_5_negative'] = top_negative_df[['text', 'confidence', 'author']].to_dict('records') if len(top_negative_df) > 0 else []

        # Add sentiment strength distribution
        if 'confidence' in df.columns:
            # High confidence (>0.95), Medium (0.75-0.95), Low (<0.75)
            high_conf = len(df[df['confidence'] > 0.95])
            med_conf = len(df[(df['confidence'] >= 0.75) & (df['confidence'] <= 0.95)])
            low_conf = len(df[df['confidence'] < 0.75])

            stats['confidence_distribution'] = {
                'high_confidence': high_conf,
                'medium_confidence': med_conf,
                'low_confidence': low_conf,
                'high_confidence_pct': round((high_conf / total) * 100, 2),
                'medium_confidence_pct': round((med_conf / total) * 100, 2),
                'low_confidence_pct': round((low_conf / total) * 100, 2)
            }

        # Add emotion distribution if available
        if 'emotion' in df.columns:
            emotion_counts = df['emotion'].value_counts().to_dict()
            stats['emotion_distribution'] = emotion_counts
            stats['dominant_emotion'] = df['emotion'].mode()[0] if not df['emotion'].empty else 'N/A'

        # Add text statistics
        if 'text_length' in df.columns:
            stats['avg_text_length'] = round(df['text_length'].mean(), 2)
            stats['avg_word_count'] = round(df['word_count'].mean(), 2)

        # Add engagement metrics if available
        if 'likes' in df.columns:
            stats['total_likes'] = int(df['likes'].sum())
            stats['avg_likes'] = round(df['likes'].mean(), 2)
            most_liked = df.nlargest(1, 'likes')[['text', 'likes', 'sentiment']].to_dict('records')
            stats['most_liked_comment'] = most_liked[0] if most_liked else None

        # Extract keywords
        texts = df['text'].tolist()
        keywords = self.extract_keywords(texts, top_n=15)
        stats['top_keywords'] = keywords

        # Add toxicity statistics if available
        if 'is_toxic' in df.columns:
            toxic_count = df['is_toxic'].sum()
            stats['toxic_count'] = int(toxic_count)
            stats['toxic_percentage'] = round((toxic_count / total) * 100, 2)
            stats['avg_toxicity_score'] = round(df['toxicity'].mean(), 4)

            # Find most toxic comment
            if toxic_count > 0:
                most_toxic = df.nlargest(1, 'toxicity')[['text', 'toxicity', 'sentiment']].to_dict('records')
                stats['most_toxic_comment'] = most_toxic[0] if most_toxic else None

                # Top 5 most toxic comments
                top_toxic_df = df[df['is_toxic'] == True].nlargest(5, 'toxicity')
                stats['top_5_toxic'] = top_toxic_df[['text', 'toxicity', 'sentiment', 'author']].to_dict('records') if len(top_toxic_df) > 0 else []

            # Toxicity breakdown
            stats['toxicity_breakdown'] = {
                'severe_toxicity': round(df['severe_toxicity'].mean(), 4),
                'obscene': round(df['obscene'].mean(), 4),
                'threat': round(df['threat'].mean(), 4),
                'insult': round(df['insult'].mean(), 4),
                'identity_hate': round(df['identity_hate'].mean(), 4)
            }

        # Engagement patterns if likes are available
        if 'likes' in df.columns and df['likes'].sum() > 0:
            # Correlation between sentiment and engagement
            positive_avg_likes = df[df['sentiment'] == 'POSITIVE']['likes'].mean()
            negative_avg_likes = df[df['sentiment'] == 'NEGATIVE']['likes'].mean()

            stats['engagement_patterns'] = {
                'positive_avg_likes': round(positive_avg_likes, 2) if not pd.isna(positive_avg_likes) else 0,
                'negative_avg_likes': round(negative_avg_likes, 2) if not pd.isna(negative_avg_likes) else 0,
            }

            # Top engaging comments (by likes)
            top_engaging = df.nlargest(5, 'likes')[['text', 'likes', 'sentiment', 'author']].to_dict('records')
            stats['top_5_engaging'] = top_engaging if top_engaging else []

        return stats


if __name__ == "__main__":
    # Example usage
    analyzer = SentimentAnalyzer()

    # Test with sample comments
    sample_comments = [
        {'text': 'This video is absolutely amazing! Love it!', 'author': 'User1'},
        {'text': 'Terrible content, waste of time', 'author': 'User2'},
        {'text': 'Pretty good explanation, thanks', 'author': 'User3'},
        {'text': 'Not what I expected, very disappointing', 'author': 'User4'},
        {'text': 'Best tutorial ever! Helped me so much', 'author': 'User5'}
    ]

    # Analyze
    results_df = analyzer.analyze_comments(sample_comments)
    print("\nAnalysis Results:")
    print(results_df[['text', 'sentiment', 'confidence']])

    # Get summary
    print("\nSummary Statistics:")
    stats = analyzer.get_summary_stats(results_df)
    for key, value in stats.items():
        if key not in ['most_positive', 'most_negative']:
            print(f"{key}: {value}")
