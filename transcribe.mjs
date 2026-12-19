// npm install apify-client
// APIFY_TOKEN=... node transcribe.mjs
import { ApifyClient } from 'apify-client';

const client = new ApifyClient({ token: process.env.APIFY_TOKEN });

const run = await client.actor('bos_labs/audio-video-transcriber').call({
    urls: ['https://github.com/openai/whisper/raw/main/tests/jfk.flac'],
    model: 'base',
    language: 'auto',
    includeSrt: true,
});

const { items } = await client.dataset(run.defaultDatasetId).listItems();
for (const item of items) console.log(item.status, item.text, item.srtUrl);
