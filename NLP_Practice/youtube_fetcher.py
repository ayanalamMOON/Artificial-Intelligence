"""
YouTube Data Fetcher
Fetches comments from YouTube videos using yt-dlp and YouTube Data API v3
"""

import os
import json
from typing import List, Dict, Optional
from dotenv import load_dotenv
from googleapiclient.discovery import build
from googleapiclient.errors import HttpError
import yt_dlp

load_dotenv()


class YouTubeFetcher:
    """Fetch comments from YouTube videos"""

    def __init__(self, api_key: Optional[str] = None):
        """
        Initialize YouTube fetcher

        Args:
            api_key: YouTube Data API key (if None, loads from .env)
        """
        self.api_key = api_key or os.getenv('YOUTUBE_API_KEY')
        self.youtube = None
        if self.api_key:
            self.youtube = build('youtube', 'v3', developerKey=self.api_key)

    def extract_video_id(self, url: str) -> str:
        """
        Extract video ID from YouTube URL

        Args:
            url: YouTube video URL

        Returns:
            Video ID string
        """
        ydl_opts = {'quiet': True, 'no_warnings': True}
        with yt_dlp.YoutubeDL(ydl_opts) as ydl:
            info = ydl.extract_info(url, download=False)
            return info.get('id', '')

    def get_comments_ytdlp(self, video_url: str, max_comments: int = 200) -> List[Dict]:
        """
        Fetch comments using yt-dlp (no API key needed)

        Args:
            video_url: YouTube video URL
            max_comments: Maximum number of comments to fetch

        Returns:
            List of comment dictionaries
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
            'extract_flat': False,
            'getcomments': True,
        }

        comments = []

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=False)

                video_comments = info.get('comments', [])

                for comment in video_comments[:max_comments]:
                    comments.append({
                        'text': comment.get('text', ''),
                        'author': comment.get('author', 'Unknown'),
                        'likes': comment.get('like_count', 0),
                        'timestamp': comment.get('timestamp', 0)
                    })

        except Exception as e:
            print(f"Error fetching comments with yt-dlp: {e}")

        return comments

    def get_comments_api(self, video_id: str, max_comments: int = 200) -> List[Dict]:
        """
        Fetch comments using YouTube Data API v3

        Args:
            video_id: YouTube video ID
            max_comments: Maximum number of comments to fetch

        Returns:
            List of comment dictionaries
        """
        if not self.youtube:
            raise ValueError("YouTube API key not configured")

        comments = []

        try:
            request = self.youtube.commentThreads().list(
                part='snippet',
                videoId=video_id,
                maxResults=min(max_comments, 100),
                textFormat='plainText'
            )

            while request and len(comments) < max_comments:
                response = request.execute()

                for item in response['items']:
                    comment = item['snippet']['topLevelComment']['snippet']
                    comments.append({
                        'text': comment['textDisplay'],
                        'author': comment['authorDisplayName'],
                        'likes': comment['likeCount'],
                        'published_at': comment['publishedAt']
                    })

                # Get next page
                if 'nextPageToken' in response and len(comments) < max_comments:
                    request = self.youtube.commentThreads().list(
                        part='snippet',
                        videoId=video_id,
                        maxResults=min(max_comments - len(comments), 100),
                        pageToken=response['nextPageToken'],
                        textFormat='plainText'
                    )
                else:
                    request = None

        except HttpError as e:
            print(f"API Error: {e}")

        return comments

    def get_video_metadata(self, video_url: str) -> Dict:
        """
        Get video metadata using yt-dlp

        Args:
            video_url: YouTube video URL

        Returns:
            Dictionary with video metadata
        """
        ydl_opts = {
            'quiet': True,
            'no_warnings': True,
        }

        try:
            with yt_dlp.YoutubeDL(ydl_opts) as ydl:
                info = ydl.extract_info(video_url, download=False)
                return {
                    'title': info.get('title', ''),
                    'channel': info.get('uploader', ''),
                    'views': info.get('view_count', 0),
                    'likes': info.get('like_count', 0),
                    'duration': info.get('duration', 0),
                    'description': info.get('description', '')[:500]  # First 500 chars
                }
        except Exception as e:
            print(f"Error fetching metadata: {e}")
            return {}


if __name__ == "__main__":
    # Example usage
    fetcher = YouTubeFetcher()

    # Sample video URL (replace with any YouTube video)
    video_url = "https://www.youtube.com/watch?v=dQw4w9WgXcQ"

    # Get metadata
    print("Fetching video metadata...")
    metadata = fetcher.get_video_metadata(video_url)
    print(f"Title: {metadata.get('title')}")
    print(f"Channel: {metadata.get('channel')}")

    # Get comments using yt-dlp (no API key needed)
    print("\nFetching comments...")
    comments = fetcher.get_comments_ytdlp(video_url, max_comments=50)
    print(f"Fetched {len(comments)} comments")

    if comments:
        print(f"\nSample comment: {comments[0]['text'][:100]}...")
