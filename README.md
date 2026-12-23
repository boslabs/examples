# Bos Labs examples

Copy-paste examples for the Bos Labs tools on Apify. Each tool is a hosted API: send links, get structured JSON back. No servers or GPUs to run, and no OpenAI key.

**Founding-user offer:** your first $0.50 of usage on each tool is free until Jan 31.

| Tool | What you send | What you get back |
|---|---|---|
| [PDF, DOCX & Scanned PDF (OCR) to Markdown for RAG](https://apify.com/bos_labs/document-to-markdown-rag) | Links to PDF, Word, PowerPoint, Excel, EPUB, HTML files | Markdown plus heading-aware RAG chunks with token counts |
| [Audio & Video Transcriber (Whisper)](https://apify.com/bos_labs/audio-video-transcriber) | Direct links to audio or video files | Text, timestamped segments, SRT and VTT subtitles |
| [Video Frame Extractor](https://apify.com/bos_labs/video-frame-extractor-llm) | Video file links | Scene keyframes plus transcript, ready for vision models |
| [Curl to API Runner](https://apify.com/bos_labs/bulk-http-request-runner) | curl commands or request lists | One JSON row per response |
| [Text to Speech (Kokoro)](https://apify.com/bos_labs/text-to-speech-kokoro) | Text, articles or PDFs | MP3 audio |
| [Website Screenshot & PDF Capture](https://apify.com/bos_labs/website-screenshot-pdf) | URLs | Full-page PNG/JPEG or PDF |

## Quick start

1. Get your API token from [Apify Console > Settings > Integrations](https://console.apify.com/settings/integrations).
2. `pip install "apify-client>=3"` or `npm install apify-client`.
3. Run one of the examples below.

## Examples

- [`pdf_to_rag_chunks.py`](pdf_to_rag_chunks.py): convert PDFs, including scanned ones, into chunks for a vector database.
- [`transcribe_podcast_feed.py`](transcribe_podcast_feed.py): pull the latest episodes from a podcast RSS feed and transcribe them.
- [`transcribe.mjs`](transcribe.mjs): the same transcriber from Node.js.
- [`mcp-config.json`](mcp-config.json): give Claude, Cursor or any MCP client the document and transcription tools.

## Use from n8n, Make or Zapier

Each of these has an Apify integration. Pick **Run Actor**, paste the tool ID (for example `bos_labs/document-to-markdown-rag`), and pass the same JSON input shown in the examples.

## Feedback

Open an issue here or on the tool's **Issues** tab on Apify. We read every one and usually reply within a day.

---
Bos Labs builds small, tested tools for AI and automation work.
