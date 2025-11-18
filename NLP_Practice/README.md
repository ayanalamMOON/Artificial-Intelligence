# YouTube Sentiment Analysis

A modern NLP project that performs sentiment analysis on YouTube video comments using DistilBERT, a lightweight pre-trained transformer model.

## Features

- **No Training Required**: Uses pre-trained DistilBERT model (fast and accurate)
- **Emotion Detection**: Identifies 7 emotions (joy, anger, sadness, fear, surprise, disgust, neutral)
- **Toxicity Detection**: Detects toxic, obscene, threatening, insulting, and hate speech content
- **Keyword Extraction**: Automatically extracts most common topics and themes
- **Sentiment Trends**: Visualize how sentiment changes over time
- **Interactive Web UI**: Beautiful Streamlit dashboard with real-time analysis
- **Enhanced Analytics**: Top N comments, confidence distribution, engagement patterns
- **Multiple Data Sources**: Fetch comments via yt-dlp (no API key) or YouTube Data API
- **Fast Processing**: Optimized batch processing with GPU support
- **Rich Visualizations**: Generate charts, graphs, and trend analysis (CLI + Web UI)
- **Detailed Results**: CSV exports, JSON summaries, and visual reports
- **Easy to Use**: Simple command-line interface + interactive web interface

## Technologies

- **yt-dlp**: YouTube data extraction (no API key needed)
- **YouTube Data API v3**: Official API for comment fetching
- **Transformers (Hugging Face)**: DistilBERT sentiment + RoBERTa emotion models
- **Detoxify**: Toxicity and hate speech detection
- **PyTorch**: Deep learning framework
- **Pandas**: Data processing and analysis
- **Matplotlib/Seaborn**: Static visualization and charting
- **Plotly**: Interactive charts and graphs
- **Streamlit**: Interactive web dashboard

## Model Information

This project uses **DistilBERT** (`distilbert-base-uncased-finetuned-sst-2-english`):
- 40% smaller than BERT
- 60% faster than BERT
- Retains 97% of BERT's performance
- Already fine-tuned on the SST-2 sentiment dataset
- Ready to use without additional training

## Installation

### 1. Clone or download this project

### 2. Create and activate UV virtual environment

```bash
# Create UV environment
uv venv

# Activate (Windows Git Bash)
source .venv/Scripts/activate

# Activate (Windows CMD)
.venv\Scripts\activate.bat

# Activate (Linux/Mac)
source .venv/bin/activate
```

### 3. Install dependencies

```bash
# Using UV (recommended - faster)
uv pip install -r requirements.txt

# Or using pip
pip3 install -r requirements.txt
```

### 4. (Optional) Set up YouTube API key

For higher rate limits and more reliable access:

1. Create a project in [Google Cloud Console](https://console.cloud.google.com/)
2. Enable YouTube Data API v3
3. Create API credentials
4. Copy `.env.example` to `.env`
5. Add your API key to `.env`:
   ```
   YOUTUBE_API_KEY=your_actual_api_key_here
   ```

**Note**: API key is optional! The tool works with yt-dlp by default.

## Usage

### 🌐 Web Interface (Streamlit - Recommended)

Launch the interactive web dashboard:

```bash
streamlit run streamlit_app.py
```

Then open your browser to `http://localhost:8501`

**Features:**
- 🎨 Beautiful, responsive UI
- 📊 Interactive charts (Plotly)
- 🔄 Real-time analysis
- 📥 Download results as CSV
- 💬 View full comment text
- 📈 Advanced visualizations

---

### 💻 Command Line Interface

### Basic Usage (No API Key Needed)

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID"
```

### Analyze More Comments

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" -n 200
```

### Use YouTube API (Requires API Key)

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --use-api
```

### Custom Output Directory

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" -o my_results
```

### Don't Save Results (Print Only)

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --no-save
```

### Generate Visualizations

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --visualize
```

### Disable Emotion Detection (Faster)

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --no-emotions
```

### Disable Toxicity Detection (Faster)

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" --no-toxicity
```

### Full Analysis with All Features

```bash
python main.py "https://www.youtube.com/watch?v=VIDEO_ID" -n 500 --visualize
```

## Example Output

```
YouTube Sentiment Analysis
============================================================

Fetching data from: https://www.youtube.com/watch?v=...

Video: Amazing Tutorial Video
   Channel: Tech Channel
   Views: 1,234,567

Fetching up to 200 comments...
Fetched 200 comments (187 with valid text)

Analyzing sentiment with DistilBERT...
Loading emotion detection model...
Analyzing sentiment: 100%|############| 24/24 [00:08<00:00,  2.89it/s]
Detecting emotions: 100%|############| 24/24 [00:06<00:00,  3.54it/s]

============================================================
SENTIMENT ANALYSIS SUMMARY
============================================================

Total Comments Analyzed: 187

Positive: 142 (75.94%)
Negative: 45 (24.06%)

Overall Audience Sentiment: POSITIVE
Sentiment Score: 0.6847 (range: -1 to +1)

Average Confidence: 0.9823

------------------------------------------------------------
EMOTION ANALYSIS
------------------------------------------------------------

Dominant Emotion: JOY

Emotion Distribution:
  Joy: 98 (52.4%)
  Neutral: 42 (22.5%)
  Surprise: 24 (12.8%)
  Anger: 15 (8.0%)
  Sadness: 8 (4.3%)

------------------------------------------------------------
TEXT STATISTICS
------------------------------------------------------------

Average Comment Length: 87 characters
Average Word Count: 14.3 words

------------------------------------------------------------
ENGAGEMENT METRICS
------------------------------------------------------------

Total Likes: 3,847
Average Likes per Comment: 20.57

Most Liked Comment (142 likes, POSITIVE):
   "This tutorial saved my project! Clear, concise, and absolutely brilliant..."

------------------------------------------------------------
TOP KEYWORDS
------------------------------------------------------------

tutorial (45), great (38), helpful (32), thanks (28), amazing (24),
learned (21), perfect (19), clear (17), best (15), awesome (14)

------------------------------------------------------------
EXAMPLE COMMENTS
------------------------------------------------------------

Most Positive Comment (confidence: 0.9998)
   "This is absolutely brilliant! Best explanation I've ever seen..."

Most Negative Comment (confidence: 0.9991)
   "Terrible tutorial, complete waste of time..."

============================================================

Generating visualizations...
  Created: results/viz_20251118_143022_sentiment_dist.png
  Created: results/viz_20251118_143022_emotion_dist.png
  Created: results/viz_20251118_143022_keywords.png
  Created: results/viz_20251118_143022_timeline.png
  Created: results/viz_20251118_143022_confidence.png

Saving results...
Saved detailed results to: results/sentiment_analysis_20251118_143022.csv
Saved summary to: results/sentiment_analysis_20251118_143022_summary.json

Analysis complete!
```

## Output Files

### CSV File
Contains all comments with:
- Original text
- Author
- Sentiment (POSITIVE/NEGATIVE)
- Confidence score
- Emotion label (joy, anger, sadness, etc.)
- Emotion confidence
- Toxicity flags (is_toxic, toxicity score, subcategories)
- Text length and word count
- Likes count
- Timestamp

### JSON Summary
Contains:
- Video URL and metadata
- Analysis timestamp
- Sentiment statistics
- Emotion distribution
- Toxicity statistics and breakdown
- Engagement metrics
- Top keywords
- Example comments

### Visualization Files (with --visualize)
- Sentiment distribution pie chart
- Emotion distribution bar chart
- Top keywords visualization
- Sentiment timeline/trend graph
- Confidence score histograms

## Command Line Arguments

```
positional arguments:
  video_url             YouTube video URL

optional arguments:
  -h, --help            Show help message
  -n, --max-comments    Maximum number of comments (default: 200)
  -o, --output-dir      Output directory (default: results)
  --use-api             Use YouTube API instead of yt-dlp
  --no-save             Don't save results to files
  --visualize           Generate visualization charts and graphs
  --no-emotions         Disable emotion detection (faster processing)
  --no-toxicity         Disable toxicity detection (faster processing)
```

## Project Structure

```
NLP_Practice/
|-- main.py                  # Main application script
|-- youtube_fetcher.py       # YouTube data fetching module
|-- sentiment_analyzer.py    # Sentiment + emotion analysis models
|-- visualization.py         # Chart and graph generation
|-- requirements.txt         # Python dependencies
|-- .env.example             # Environment variables template
|-- .gitignore               # Git ignore rules
|-- README.md                # This file
`-- results/                 # Output directory (created automatically)
    |-- *.csv                # Detailed analysis results
    |-- *_summary.json       # Summary statistics
    `-- viz_*.png            # Visualization charts
```

## Performance Tips

1. **GPU Acceleration**: If you have NVIDIA GPU, install CUDA-enabled PyTorch for 3-5x faster processing
2. **Batch Size**: The default batch size (8) works well for most systems
3. **Comment Limit**: Start with 100 comments, increase if needed
4. **Model Caching**: First run downloads the model (~250MB), subsequent runs are instant

## Troubleshooting

### "No comments found"
- Check if the video has comments enabled
- Try a different video
- Use `--use-api` flag with API key

### "API quota exceeded"
- Use yt-dlp method (default, no API key needed)
- Wait 24 hours for quota reset
- Create a new API key

### Slow processing
- Reduce number of comments with `-n 50`
- Check if GPU is being used
- Close other applications

### Model download fails
- Check internet connection
- Try again (downloads resume automatically)
- Use a VPN if Hugging Face is blocked

## Sample Test Videos

Here are some videos you can test with (public, comments enabled):

```bash
# Tech tutorial (usually positive)
python main.py "https://www.youtube.com/watch?v=dQw4w9WgXcQ" -n 50

# Any public video with comments enabled
python main.py "YOUR_VIDEO_URL" -n 100
```

## Why DistilBERT?

- **Small Size**: Only 66M parameters vs BERT's 110M
- **Fast**: Processes 100 comments in ~5-10 seconds on CPU
- **Accurate**: 97% of BERT's performance on sentiment tasks
- **Pre-trained**: No need to collect training data or train
- **Modern**: State-of-the-art NLP without the overhead

## License

This project is for educational purposes.

## Contributing

Feel free to open issues or submit pull requests!

## Acknowledgments

- Hugging Face for Transformers library
- yt-dlp team for excellent YouTube extraction
- Google for YouTube Data API

---

**Happy Analyzing!**
