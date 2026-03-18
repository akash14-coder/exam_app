import os
import requests
from rest_framework.views import APIView
from rest_framework.response import Response
from rest_framework import status

class VideoResourceAPIView(APIView):
    def get(self, request):
        query = request.query_params.get("q", "UPSC preparation")
        api_key = os.environ.get("YOUTUBE_API_KEY", "")

        # Try live fetch
        if api_key and api_key != 'YOUR_YOUTUBE_API_KEY':
            url = "https://www.googleapis.com/youtube/v3/search"
            params = {
                "part": "snippet",
                "q": query,
                "type": "video",
                "maxResults": 10,
                "key": api_key
            }
            try:
                res = requests.get(url, params=params, timeout=5)
                res.raise_for_status()
                data = res.json()
                videos = []
                for item in data.get("items", []):
                    snippet = item.get("snippet", {})
                    video_id = item.get("id", {}).get("videoId")
                    videos.append({
                        "title": snippet.get("title"),
                        "thumbnail": snippet.get("thumbnails", {}).get("medium", {}).get("url"),
                        "channel_name": snippet.get("channelTitle"),
                        "video_link": f"https://www.youtube.com/watch?v={video_id}" if video_id else None
                    })
                if videos:
                    return Response(videos, status=status.HTTP_200_OK)
            except Exception as e:
                print(f"YouTube API Error: {e}")

        # Fallback to mock videos
        mock_videos = [
            {
                "title": f"Complete {query} Strategy 2024",
                "thumbnail": "https://i.ytimg.com/vi/dQw4w9WgXcQ/hqdefault.jpg",
                "channel_name": "Exam Prep Masters",
                "video_link": "https://youtube.com/watch?v=dQw4w9WgXcQ"
            },
            {
                "title": f"Top 10 Tips for {query}",
                "thumbnail": "https://i.ytimg.com/vi/jNQXAC9IVRw/hqdefault.jpg",
                "channel_name": "Study With Me",
                "video_link": "https://youtube.com/watch?v=jNQXAC9IVRw"
            },
            {
                "title": f"Must Read Books for {query}",
                "thumbnail": "https://i.ytimg.com/vi/P-3GOo_nWoc/hqdefault.jpg",
                "channel_name": "Topper's Talk",
                "video_link": "https://youtube.com/watch?v=P-3GOo_nWoc"
            }
        ]
        return Response(mock_videos, status=status.HTTP_200_OK)

class PDFResourceAPIView(APIView):
    def get(self, request):
        query = request.query_params.get("q", "UPSC notes PDF")
        api_key = os.environ.get("GOOGLE_SEARCH_API_KEY", "")
        cx = os.environ.get("GOOGLE_CX", "")

        # Try live fetch
        if api_key and cx and api_key != 'YOUR_GOOGLE_SEARCH_API_KEY':
            url = "https://www.googleapis.com/customsearch/v1"
            params = {
                "key": api_key,
                "cx": cx,
                "q": query,
                "fileType": "pdf",
                "num": 10
            }
            try:
                res = requests.get(url, params=params, timeout=5)
                res.raise_for_status()
                data = res.json()
                pdfs = []
                for item in data.get("items", []):
                    pdfs.append({
                        "title": item.get("title"),
                        "link": item.get("link"),
                        "snippet": item.get("snippet")
                    })
                if pdfs:
                    return Response(pdfs, status=status.HTTP_200_OK)
            except Exception as e:
                print(f"Google Search API Error: {e}")

        # Fallback to mock pdfs
        mock_pdfs = [
            {
                "title": f"Handwritten {query} Revision Notes",
                "link": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
                "snippet": "Comprehensive revision material covering the entire syllabus compiled from topper's notes."
            },
            {
                "title": f"Previous Year {query} Questions Answered",
                "link": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
                "snippet": "Solved papers from the last 10 years with detailed explanations."
            },
            {
                "title": f"Current Affairs Monthly Digest for {query}",
                "link": "https://www.w3.org/WAI/ER/tests/xhtml/testfiles/resources/pdf/dummy.pdf",
                "snippet": "A complete round up of the last 6 months of national and international news."
            }
        ]
        return Response(mock_pdfs, status=status.HTTP_200_OK)
