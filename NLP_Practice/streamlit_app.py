"""
Enhanced Streamlit UI for YouTube Sentiment Analysis
Interactive dashboard with detailed visualizations and analysis
"""

import streamlit as st
import pandas as pd
import plotly.express as px
import plotly.graph_objects as go
from plotly.subplots import make_subplots
from youtube_fetcher import YouTubeFetcher
from sentiment_analyzer import SentimentAnalyzer
from datetime import datetime
import json

# Page configuration
st.set_page_config(
    page_title="YouTube Sentiment Analyzer",
    page_icon="🎬",
    layout="wide",
    initial_sidebar_state="expanded"
)

# Custom CSS
st.markdown("""
<style>
    .main-header {
        font-size: 2.5rem;
        font-weight: bold;
        text-align: center;
        color: #FF0000;
        margin-bottom: 1rem;
    }
    .sub-header {
        font-size: 1.5rem;
        font-weight: bold;
        color: #282828;
        margin-top: 2rem;
        margin-bottom: 1rem;
    }
    .metric-card {
        background-color: #f0f2f6;
        padding: 1rem;
        border-radius: 0.5rem;
        border-left: 4px solid #FF0000;
    }
    .positive-badge {
        background-color: #d4edda;
        color: #155724;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
    .negative-badge {
        background-color: #f8d7da;
        color: #721c24;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
    .toxic-badge {
        background-color: #fff3cd;
        color: #856404;
        padding: 0.25rem 0.5rem;
        border-radius: 0.25rem;
        font-weight: bold;
    }
</style>
""", unsafe_allow_html=True)


def create_sentiment_pie_chart(stats):
    """Create interactive pie chart for sentiment distribution"""
    labels = ['Positive', 'Negative']
    values = [stats['positive_count'], stats['negative_count']]
    colors = ['#2ecc71', '#e74c3c']

    fig = go.Figure(data=[go.Pie(
        labels=labels,
        values=values,
        marker=dict(colors=colors),
        hole=0.3,
        textinfo='label+percent',
        textfont_size=14
    )])

    fig.update_layout(
        title="Sentiment Distribution",
        height=400,
        showlegend=True
    )

    return fig


def create_emotion_bar_chart(stats):
    """Create bar chart for emotion distribution"""
    if not stats.get('emotion_distribution'):
        return None

    emotions = stats['emotion_distribution']
    df = pd.DataFrame(list(emotions.items()), columns=['Emotion', 'Count'])
    df = df.sort_values('Count', ascending=False)

    fig = px.bar(
        df,
        x='Emotion',
        y='Count',
        title='Emotion Distribution',
        color='Count',
        color_continuous_scale='Viridis',
        text='Count'
    )

    fig.update_traces(texttemplate='%{text}', textposition='outside')
    fig.update_layout(height=400, showlegend=False)

    return fig


def create_confidence_histogram(df):
    """Create histogram of confidence scores"""
    fig = px.histogram(
        df,
        x='confidence',
        nbins=30,
        title='Confidence Score Distribution',
        color='sentiment',
        color_discrete_map={'POSITIVE': '#2ecc71', 'NEGATIVE': '#e74c3c'},
        marginal='box'
    )

    fig.update_layout(height=400)
    return fig


def create_sentiment_timeline(df):
    """Create timeline showing sentiment trends"""
    df_copy = df.copy()
    df_copy['index'] = range(len(df_copy))
    df_copy['sentiment_value'] = df_copy['sentiment'].map({
        'POSITIVE': 1,
        'NEGATIVE': -1,
        'NEUTRAL': 0
    }).fillna(0)

    # Rolling average
    window = min(20, len(df_copy) // 5) if len(df_copy) > 5 else 1
    df_copy['rolling_avg'] = df_copy['sentiment_value'].rolling(window=window, center=True).mean()

    fig = go.Figure()

    # Scatter plot for individual comments
    colors = df_copy['sentiment'].map({
        'POSITIVE': '#2ecc71',
        'NEGATIVE': '#e74c3c',
        'NEUTRAL': '#95a5a6'
    })

    fig.add_trace(go.Scatter(
        x=df_copy['index'],
        y=df_copy['sentiment_value'],
        mode='markers',
        marker=dict(color=colors, size=6, opacity=0.5),
        name='Individual Comments',
        text=df_copy['text'].str[:100],
        hovertemplate='%{text}<extra></extra>'
    ))

    # Rolling average line
    fig.add_trace(go.Scatter(
        x=df_copy['index'],
        y=df_copy['rolling_avg'],
        mode='lines',
        line=dict(color='#3498db', width=3),
        name=f'Trend (window={window})'
    ))

    fig.add_hline(y=0, line_dash="dash", line_color="gray", opacity=0.5)

    fig.update_layout(
        title='Sentiment Trend Over Time',
        xaxis_title='Comment Number',
        yaxis_title='Sentiment',
        height=400,
        hovermode='closest'
    )

    return fig


def create_toxicity_gauge(avg_toxicity):
    """Create gauge chart for average toxicity"""
    fig = go.Figure(go.Indicator(
        mode="gauge+number",
        value=avg_toxicity * 100,
        domain={'x': [0, 1], 'y': [0, 1]},
        title={'text': "Average Toxicity Level"},
        gauge={
            'axis': {'range': [None, 100]},
            'bar': {'color': "darkred"},
            'steps': [
                {'range': [0, 30], 'color': "lightgreen"},
                {'range': [30, 70], 'color': "yellow"},
                {'range': [70, 100], 'color': "red"}
            ],
            'threshold': {
                'line': {'color': "red", 'width': 4},
                'thickness': 0.75,
                'value': 50
            }
        }
    ))

    fig.update_layout(height=300)
    return fig


def display_comment_card(comment, index, badge_type="positive"):
    """Display a formatted comment card"""
    badge_class = f"{badge_type}-badge"

    if badge_type == "positive":
        score_label = f"Confidence: {comment.get('confidence', 0):.4f}"
    elif badge_type == "negative":
        score_label = f"Confidence: {comment.get('confidence', 0):.4f}"
    elif badge_type == "toxic":
        score_label = f"Toxicity: {comment.get('toxicity', 0):.4f}"
    else:
        score_label = f"Likes: {comment.get('likes', 0)}"

    author = comment.get('author', 'Unknown')
    text = comment.get('text', '')

    st.markdown(f"""
    <div class="metric-card">
        <div style="display: flex; justify-content: space-between; align-items: center; margin-bottom: 0.5rem;">
            <span class="{badge_class}">#{index}</span>
            <span style="color: #666; font-size: 0.9rem;">{score_label}</span>
        </div>
        <div style="margin-bottom: 0.5rem;">
            <strong>{author}</strong>
        </div>
        <div style="color: #333;">
            "{text}"
        </div>
    </div>
    """, unsafe_allow_html=True)


def main():
    # Header
    st.markdown('<p class="main-header">🎬 YouTube Sentiment Analyzer</p>', unsafe_allow_html=True)
    st.markdown("### Analyze audience sentiment from YouTube video comments using AI")

    # Sidebar
    with st.sidebar:
        st.header("⚙️ Settings")

        video_url = st.text_input(
            "YouTube Video URL",
            placeholder="https://www.youtube.com/watch?v=...",
            help="Paste the full YouTube video URL"
        )

        max_comments = st.slider(
            "Maximum Comments",
            min_value=50,
            max_value=1000,
            value=200,
            step=50,
            help="Number of comments to analyze"
        )

        use_api = st.checkbox(
            "Use YouTube API",
            value=False,
            help="Requires API key in .env file"
        )

        enable_emotions = st.checkbox("Enable Emotion Detection", value=True)
        enable_toxicity = st.checkbox("Enable Toxicity Detection", value=True)

        analyze_button = st.button("🚀 Analyze Comments", type="primary", width="stretch")

        st.markdown("---")
        st.markdown("### About")
        st.markdown("""
        This tool uses advanced NLP models:
        - **DistilBERT** for sentiment
        - **RoBERTa** for emotions
        - **Detoxify** for toxicity
        """)

    # Main content
    if analyze_button and video_url:
        with st.spinner("🔍 Fetching video data..."):
            fetcher = YouTubeFetcher()

            # Get metadata
            metadata = fetcher.get_video_metadata(video_url)

            if metadata:
                st.success(f"✅ Found: **{metadata['title']}**")
                col1, col2, col3 = st.columns(3)
                with col1:
                    st.metric("Channel", metadata['channel'])
                with col2:
                    st.metric("Views", f"{metadata['views']:,}")
                with col3:
                    st.metric("Likes", f"{metadata.get('likes', 0):,}")

            # Fetch comments
            if use_api:
                video_id = fetcher.extract_video_id(video_url)
                comments = fetcher.get_comments_api(video_id, max_comments)
            else:
                comments = fetcher.get_comments_ytdlp(video_url, max_comments)

            if not comments:
                st.error("❌ No comments found. Try a different video or enable comments.")
                return

            # Filter valid comments
            valid_comments = [c for c in comments if c.get('text', '').strip()]
            st.info(f"📊 Analyzing {len(valid_comments)} comments...")

        with st.spinner("🤖 Running AI analysis..."):
            # Analyze
            analyzer = SentimentAnalyzer(
                enable_emotions=enable_emotions,
                enable_toxicity=enable_toxicity
            )

            results_df = analyzer.analyze_comments(valid_comments)
            stats = analyzer.get_summary_stats(results_df)

        st.success("✨ Analysis Complete!")

        # Display results
        st.markdown("---")

        # Overview metrics
        st.markdown('<p class="sub-header">📈 Overview</p>', unsafe_allow_html=True)

        col1, col2, col3, col4 = st.columns(4)
        with col1:
            st.metric("Total Comments", stats['total_comments'])
        with col2:
            st.metric("Positive", f"{stats['positive_percentage']}%",
                     delta=f"{stats['positive_count']} comments")
        with col3:
            st.metric("Negative", f"{stats['negative_percentage']}%",
                     delta=f"{stats['negative_count']} comments")
        with col4:
            st.metric("Overall Sentiment", stats['overall_sentiment'])

        # Sentiment score
        st.markdown("### Sentiment Score")
        score = stats['sentiment_score']
        st.progress((score + 1) / 2)
        st.markdown(f"**Score: {score:.4f}** (range: -1.0 to +1.0)")

        # Charts row 1
        st.markdown("---")
        st.markdown('<p class="sub-header">📊 Visual Analysis</p>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            fig_pie = create_sentiment_pie_chart(stats)
            st.plotly_chart(fig_pie, width="stretch")

        with col2:
            if stats.get('emotion_distribution'):
                fig_emotion = create_emotion_bar_chart(stats)
                st.plotly_chart(fig_emotion, width="stretch")

        # Timeline
        st.markdown("### Sentiment Timeline")
        fig_timeline = create_sentiment_timeline(results_df)
        st.plotly_chart(fig_timeline, width="stretch")

        # Charts row 2
        col1, col2 = st.columns(2)

        with col1:
            st.markdown("### Confidence Distribution")
            fig_conf = create_confidence_histogram(results_df)
            st.plotly_chart(fig_conf, width="stretch")

        with col2:
            if stats.get('avg_toxicity_score') is not None:
                st.markdown("### Toxicity Level")
                fig_toxic = create_toxicity_gauge(stats['avg_toxicity_score'])
                st.plotly_chart(fig_toxic, width="stretch")

        # Detailed stats
        st.markdown("---")
        st.markdown('<p class="sub-header">📋 Detailed Statistics</p>', unsafe_allow_html=True)

        tab1, tab2, tab3, tab4, tab5 = st.tabs([
            "🟢 Positive Comments",
            "🔴 Negative Comments",
            "⚠️ Toxic Comments",
            "💖 Top Engaging",
            "📊 Raw Data"
        ])

        with tab1:
            st.markdown("### Top Positive Comments")
            if stats.get('top_5_positive'):
                for i, comment in enumerate(stats['top_5_positive'], 1):
                    display_comment_card(comment, i, "positive")
                    st.markdown("<br>", unsafe_allow_html=True)
            else:
                st.info("No positive comments found")

        with tab2:
            st.markdown("### Top Negative Comments")
            if stats.get('top_5_negative'):
                for i, comment in enumerate(stats['top_5_negative'], 1):
                    display_comment_card(comment, i, "negative")
                    st.markdown("<br>", unsafe_allow_html=True)
            else:
                st.info("No negative comments found")

        with tab3:
            st.markdown("### Most Toxic Comments")
            if stats.get('top_5_toxic'):
                for i, comment in enumerate(stats['top_5_toxic'], 1):
                    display_comment_card(comment, i, "toxic")
                    st.markdown("<br>", unsafe_allow_html=True)
            else:
                st.success("✅ No toxic comments detected!")

        with tab4:
            st.markdown("### Most Engaging Comments (by likes)")
            if stats.get('top_5_engaging'):
                for i, comment in enumerate(stats['top_5_engaging'], 1):
                    display_comment_card(comment, i, "engaging")
                    st.markdown("<br>", unsafe_allow_html=True)
            else:
                st.info("Engagement data not available")

        with tab5:
            st.markdown("### Complete Analysis Data")
            st.dataframe(results_df, width="stretch", height=400)

            # Download button
            csv = results_df.to_csv(index=False).encode('utf-8')
            st.download_button(
                label="📥 Download CSV",
                data=csv,
                file_name=f"sentiment_analysis_{datetime.now().strftime('%Y%m%d_%H%M%S')}.csv",
                mime="text/csv",
                width="stretch"
            )

        # Additional insights
        st.markdown("---")
        st.markdown('<p class="sub-header">💡 Additional Insights</p>', unsafe_allow_html=True)

        col1, col2 = st.columns(2)

        with col1:
            if stats.get('confidence_distribution'):
                st.markdown("### Confidence Breakdown")
                cd = stats['confidence_distribution']
                st.write(f"**High Confidence (>0.95):** {cd['high_confidence']} ({cd['high_confidence_pct']}%)")
                st.write(f"**Medium Confidence:** {cd['medium_confidence']} ({cd['medium_confidence_pct']}%)")
                st.write(f"**Low Confidence (<0.75):** {cd['low_confidence']} ({cd['low_confidence_pct']}%)")

        with col2:
            if stats.get('top_keywords'):
                st.markdown("### Top Keywords")
                keywords = ", ".join([f"{word} ({count})" for word, count in stats['top_keywords'][:15]])
                st.write(keywords)

        if stats.get('engagement_patterns'):
            st.markdown("### Engagement Patterns")
            ep = stats['engagement_patterns']
            col1, col2 = st.columns(2)
            with col1:
                st.metric("Avg Likes - Positive", f"{ep['positive_avg_likes']:.2f}")
            with col2:
                st.metric("Avg Likes - Negative", f"{ep['negative_avg_likes']:.2f}")

    elif not video_url:
        # Welcome screen
        st.info("👈 Enter a YouTube video URL in the sidebar to get started!")

        st.markdown("### Features")
        col1, col2, col3 = st.columns(3)

        with col1:
            st.markdown("""
            #### 😊 Sentiment Analysis
            - Positive/Negative classification
            - Confidence scores
            - Overall sentiment trends
            """)

        with col2:
            st.markdown("""
            #### 🎭 Emotion Detection
            - 7 emotion categories
            - Joy, anger, sadness, fear
            - Surprise, disgust, neutral
            """)

        with col3:
            st.markdown("""
            #### ⚠️ Toxicity Detection
            - Toxic content identification
            - Severity levels
            - Multiple categories
            """)


if __name__ == "__main__":
    main()
