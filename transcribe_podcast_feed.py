"""Transcribe the latest episodes of any podcast RSS feed.

The transcriber takes direct media links, so this script reads the feed
and passes each episode's MP3 enclosure URL.

pip install "apify-client>=3"
export APIFY_TOKEN=...
"""
import os
import sys
import urllib.request
import xml.etree.ElementTree as ET

from apify_client import ApifyClient

if len(sys.argv) < 2:
    sys.exit("usage: python transcribe_podcast_feed.py <podcast RSS feed URL>")
FEED = sys.argv[1]
LATEST = 3

with urllib.request.urlopen(FEED) as resp:
    root = ET.fromstring(resp.read())

episodes = []
for item in root.iter("item"):
    enclosure = item.find("enclosure")
    if enclosure is not None and enclosure.get("url"):
        episodes.append(enclosure.get("url"))
    if len(episodes) == LATEST:
        break

client = ApifyClient(os.environ["APIFY_TOKEN"])
run = client.actor("bos_labs/audio-video-transcriber").call(
    run_input={"urls": episodes, "model": "base", "language": "auto", "includeSrt": True}
)

for ep in client.dataset(run.default_dataset_id).iterate_items():
    if ep["status"] == "ok":
        print(ep["url"], ep["billedMinutes"], "min")
        print(ep["text"][:300], "...")
        print("SRT:", ep.get("srtUrl"))
    else:
        print("failed:", ep["url"], ep.get("error"))
