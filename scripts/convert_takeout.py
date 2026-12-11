import json
from pathlib import Path
from markdownify import markdownify as md

# --- Configuration ---
INPUT_FILE = Path("MyActivity.json")
OUTPUT_DIR = Path("research/allegorical-life/provenance")

# Search window for Gemini activity in the Takeout export (UTC).
# The solo brainstorm began the evening of December 8, 2026 (ET), before
# moving to Gemini. Only the Gemini portion is in Takeout.
START_UTC = "2026-12-08T00:00:00Z"
END_UTC = "2026-12-12T00:00:00Z"

# Opening prompts (a distinctive snippet of each) of the chats to include.
# Takeout has no chat titles, but every entry carries its chat URL, so each
# snippet is used to find the chat and then all entries of that chat are kept.
# Chats are written to the transcript in this order.
CHAT_OPENING_PROMPTS = [
    "definition of sentience",
    "summarize the attached document to the average",
]


def chat_url_of(item):
    details = item.get("details") or [{}]
    return details[0].get("url")


def clean_prompt(title):
    title = title.strip()
    if title.startswith("Prompted "):
        title = title[len("Prompted "):]
    return title.strip()


def extract_conversation():
    OUTPUT_DIR.mkdir(parents=True, exist_ok=True)

    with INPUT_FILE.open("r", encoding="utf-8") as f:
        data = json.load(f)

    # Gemini Apps entries within the target UTC window, oldest first
    # (Takeout exports newest-first)
    window = sorted(
        (
            item for item in data
            if item.get("header") == "Gemini Apps"
            and START_UTC <= item.get("time", "") <= END_UTC
        ),
        key=lambda x: x.get("time", ""),
    )

    # Resolve each opening prompt to a chat URL and collect that chat's entries
    chats = []  # list of (chat_url, entries)
    for snippet in CHAT_OPENING_PROMPTS:
        first = next(
            (item for item in window
             if snippet.lower() in item.get("title", "").lower()),
            None,
        )
        if first is None or not chat_url_of(first):
            print(f'WARNING: No chat found for opening prompt containing "{snippet}". Skipped.')
            continue
        url = chat_url_of(first)
        if any(url == u for u, _ in chats):
            print(f'WARNING: "{snippet}" resolves to an already-selected chat. Skipped.')
            continue
        chat_entries = [item for item in window if chat_url_of(item) == url]
        print(f"Selected chat {url}: {len(chat_entries)} turns")
        chats.append((url, chat_entries))

    all_entries = sorted(
        (item for _, chat_entries in chats for item in chat_entries),
        key=lambda x: x.get("time", ""),
    )

    # 1. Save the unmodified raw JSON slice for provenance verification
    raw_out = OUTPUT_DIR / "takeout-excerpt.json"
    with raw_out.open("w", encoding="utf-8") as f:
        json.dump(all_entries, f, indent=2, ensure_ascii=False)

    # 2. Convert to clean GitHub-Flavored Markdown, grouped by chat
    md_lines = [
        "# Unedited Ideation Transcript (Google Takeout Export)",
        "",
        "- **Source:** Google Takeout (`MyActivity.json` — Gemini Apps)",
        f"- **Chats Captured:** {len(chats)}",
        f"- **Turns Captured:** {len(all_entries)}",
    ]
    if all_entries:
        md_lines.append(
            f"- **Time Span (UTC):** `{all_entries[0]['time']}` to `{all_entries[-1]['time']}`"
        )
    md_lines += ["", "---", ""]

    for chat_idx, (url, chat_entries) in enumerate(chats, start=1):
        md_lines += [
            f"# Chat {chat_idx}: {clean_prompt(chat_entries[0].get('title', ''))[:80]}",
            "",
            f"- **Chat URL:** {url}",
            f"- **Turns:** {len(chat_entries)}",
            f"- **Time Span (UTC):** `{chat_entries[0]['time']}` to `{chat_entries[-1]['time']}`",
            "",
            "---",
            "",
        ]

        for idx, item in enumerate(chat_entries, start=1):
            timestamp = item.get("time", "Unknown time")
            prompt = clean_prompt(item.get("title", ""))

            html_blocks = item.get("safeHtmlItem", [])
            raw_html = "\n".join(block.get("html", "") for block in html_blocks)
            response_md = md(raw_html, heading_style="ATX").strip()

            md_lines.extend([
                f"## Chat {chat_idx}, Turn {idx} — `{timestamp}`",
                "",
                "### User",
                prompt,
                "",
                "### Gemini",
                response_md if response_md else "*[No HTML response body recorded in Takeout]*",
                "",
                "---",
                "",
            ])

    md_out = OUTPUT_DIR / "transcript.md"
    md_out.write_text("\n".join(md_lines), encoding="utf-8")
    print(f"Exported {len(all_entries)} turns from {len(chats)} chats to {md_out} and {raw_out}")


if __name__ == "__main__":
    extract_conversation()
