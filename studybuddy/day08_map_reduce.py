"""Run from the project root with python -m studybuddy.day08_map_reduce."""
import hashlib
import json
import re
import time
from pathlib import Path

from studybuddy.loaders import load_pdf
from studybuddy.chains import summarise_prompt
from studybuddy.llm import get_llm

PDF = Path("data/ml_introduction.pdf")
OUT = Path("Daily/day08")
FIRST = OUT / "map-reduce-first-attempt.txt"
REPORT = OUT / "map-reduce-summarisation-output.txt"
DELAY = 2


def valid(text):
    """Check format and terminal punctuation, not factual accuracy."""
    lines = [line.strip() for line in text.splitlines() if line.strip()]
    return len(lines) == 5 and all(
        re.match(r"^[-*•]\s+\S", line)
        and line.rstrip('*_"”’)] ').endswith((".", "!", "?"))
        for line in lines
    )


def old_pages():
    """Recover only the reviewed pages from this Day 8 PDF's original run."""
    if not FIRST.exists():
        return {}
    raw = FIRST.read_text(encoding="utf-8-sig")
    if "Original Characters: 27009" not in raw or PDF.name not in raw:
        return {}
    parts = re.split(r"(?m)^Summarising Page (\d+)\.\.\.\s*\n-+\n", raw)
    # Page 3 was truncated. Page 5 overstated the generalization guarantee.
    return {int(i): s.strip() for i, s in zip(parts[1::2], parts[2::2])
            if i in {"1", "2", "4"} and valid(s)}


def run_map_reduce():
    pages = load_pdf(str(PDF))
    docs = [(n, d.page_content) for n, d in enumerate(pages, 1)
            if d.page_content.strip()]
    if not docs:
        raise ValueError("No readable pages found.")
    size = sum(len(text) for _, text in docs)
    OUT.mkdir(parents=True, exist_ok=True)
    # Keep the original log safe, even if you did not already back it up.
    if REPORT.exists() and not FIRST.exists():
        previous = REPORT.read_bytes()
        if b"Summarising Page 1..." in previous:
            FIRST.write_bytes(previous)

    model = get_llm(temperature=0, max_tokens=4096)
    # Keep the raw reply so we can check finish_reason before extracting text.
    chain = summarise_prompt | model
    key = hashlib.sha256(PDF.read_bytes() + str(summarise_prompt).encode()).hexdigest()
    folder = Path(".day08-cache") / key
    folder.mkdir(parents=True, exist_ok=True)
    legacy = old_pages() if size == 27009 and len(pages) == 12 else {}
    calls = 0
    waited = 0.0
    start = time.perf_counter()

    def generate(label, text):
        nonlocal calls, waited
        for attempt in range(1, 4):
            if calls:
                before = time.perf_counter()
                time.sleep(DELAY if attempt == 1 else 2 ** attempt)
                waited += time.perf_counter() - before
            calls += 1
            print(f"{label} | attempt {attempt}/3", flush=True)
            try:
                reply = chain.invoke({"text": text + "\n\n"
                    "Use exactly five single-line bullets starting with '- '. "
                    "End each with a full stop. Keep all qualifications. "
                    "Do not turn a probability into a guarantee."})
            except Exception as exc:
                status = getattr(exc, "status_code", None)
                if status not in (429, 500, 502, 503, 504) or attempt == 3:
                    raise
                print(f"Temporary API error {status}. Retrying.")
                continue
            meta = reply.response_metadata or {}
            reason = meta.get("finish_reason") or meta.get("done_reason")
            result = reply.content.strip() if isinstance(reply.content, str) else ""
            if reason in (None, "stop") and valid(result):
                return result
            print(f"Rejected output. Finish reason = {reason}, check five complete bullets.")
        raise RuntimeError(f"{label} failed validation. Earlier pages are saved.")

    def cached(name, label, text, recovered=None):
        path = folder / (name + ".json")
        if path.exists():
            record = json.loads(path.read_text(encoding="utf-8"))
            if valid(record["summary"]):
                print(f"{label} | saved checkpoint")
                return record["summary"], "checkpoint"
        result = recovered or generate(label, text)
        origin = "first attempt" if recovered else "new"
        temp = path.with_suffix(".tmp")
        temp.write_text(json.dumps({"summary": result, "origin": origin},
                                   ensure_ascii=False), encoding="utf-8")
        temp.replace(path)
        print(f"{label} | {origin} | saved")
        return result, origin

    # MAP — one summary per readable page
    summaries = []
    records = []
    reused = 0
    for n, text in docs:
        summary, origin = cached(f"page-{n}", f"Page {n}", text, legacy.get(n))
        reused += int(origin != "new")
        summaries.append(summary)
        records.append(f"Page {n} ({origin})\n{summary}")

    # REDUCE — combine the summaries and generate the final five bullets
    combined = "\n\n".join(summaries)
    digest = hashlib.sha256(combined.encode()).hexdigest()
    final, origin = cached("final-" + digest, "Final summary", combined)
    elapsed = time.perf_counter() - start
    metrics = "\n".join([
        f"Readable pages: {len(docs)}/{len(pages)}",
        f"Reused page summaries: {reused}",
        f"Final summary source: {origin}",
        f"Chain invocations this run (including explicit retries): {calls}",
        f"Original characters: {size}",
        f"Combined page summary characters: {len(combined)}",
        f"Final characters: {len(final)}",
        f"Character reduction: {100*(1-len(final)/size):.2f}%",
        f"Script delays this run: {waited:.2f} seconds",
        f"Processing excluding script delays: {elapsed-waited:.2f} seconds",
        f"Elapsed time this run: {elapsed:.2f} seconds",
        "Timing excludes PDF loading and earlier attempts."
    ])
    report = "\n\n".join(["EXPERIMENT 6 - MAP-REDUCE", str(PDF), *records,
                          "FINAL CONSOLIDATED SUMMARY", final, "PERFORMANCE METRICS", metrics])
    REPORT.write_text(report + "\n", encoding="utf-8")
    print(f"\n{final}\n\n{metrics}\n\nSaved to {REPORT}")


if __name__ == "__main__":
    run_map_reduce()
