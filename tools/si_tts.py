"""Sinhala voice + word timings via Microsoft edge-tts (online).
Usage: python si_tts.py script.txt voice.mp3 words.json [--voice si-LK-SameeraNeural] [--rate +0%]
words.json: [{"text": word, "start": sec, "end": sec}, ...] taken from the TTS word boundaries."""
import argparse, asyncio, json
import edge_tts

async def main(a):
    text = open(a.script, encoding="utf-8").read().strip()
    comm = edge_tts.Communicate(text, a.voice, rate=a.rate, boundary="WordBoundary")
    words = []
    with open(a.audio, "wb") as f:
        async for chunk in comm.stream():
            if chunk["type"] == "audio":
                f.write(chunk["data"])
            elif chunk["type"] == "WordBoundary":
                s = chunk["offset"] / 1e7
                words.append({"text": chunk["text"], "start": round(s, 3), "end": round(s + chunk["duration"] / 1e7, 3)})
    json.dump(words, open(a.words, "w", encoding="utf-8"), ensure_ascii=False, indent=1)
    print(f"{len(words)} words, ends at {words[-1]['end']:.2f}s")

p = argparse.ArgumentParser()
p.add_argument("script"); p.add_argument("audio"); p.add_argument("words")
p.add_argument("--voice", default="si-LK-SameeraNeural"); p.add_argument("--rate", default="+0%")
asyncio.run(main(p.parse_args()))
