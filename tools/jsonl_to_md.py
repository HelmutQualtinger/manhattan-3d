#!/usr/bin/env python3
"""Convert a Claude Code session transcript (JSONL) into a complete Markdown chat log with every tool call and its full output.

Usage: python3 -I jsonl_to_md.py SESSION.jsonl OUT.md

Per tool call the log has the input and the full, untruncated output. Not included: the model's hidden reasoning, injected
<system-reminder> blocks (instruction files, hook lines) and image data (replaced by a marker). Tokens are removed with the same
rule as md_to_html.py (a 32-hex string right after "token " or "..._TOKEN=" is learned and removed everywhere).
"""
import json
import re
import sys
import os
from datetime import datetime
from zoneinfo import ZoneInfo

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from md_to_html import redact  # noqa: E402  (same directory)

REM = re.compile(r"<system-reminder>.*?</system-reminder>", re.S)
HOOK = re.compile(r"^UserPromptSubmit hook success:.*$", re.M)


def stamp(o, secs=False):
    """Zeitstempel (UTC) des Eintrags als Ortszeit Berlin."""
    try:
        d = datetime.fromisoformat(o["timestamp"].replace("Z", "+00:00")).astimezone(ZoneInfo("Europe/Berlin"))
    except (KeyError, ValueError):
        return ""
    return d.strftime("%H:%M:%S") if secs else d.strftime("%d.%m.%Y, %H:%M Uhr")


def fence(text):
    text = text.replace("```", "``​`")           # keep the first closing fence unambiguous for the HTML converter
    return "```\n" + text.rstrip("\n") + "\n```"


def result_text(content):
    if isinstance(content, str):
        return content
    out = []
    for b in content or []:
        if isinstance(b, dict) and b.get("type") == "text":
            out.append(b.get("text", ""))
        elif isinstance(b, dict) and b.get("type") == "image":
            out.append("[Bild: %s]" % b.get("source", {}).get("media_type", "image"))
        else:
            out.append(json.dumps(b, ensure_ascii=False)[:2000])
    return "\n".join(out)


def tool_input(name, inp):
    if name == "Bash":
        return inp.get("command", "")
    if name == "Edit":
        old, new = inp.get("old_string", ""), inp.get("new_string", "")
        return "%s\n--- alt\n%s\n--- neu\n%s" % (inp.get("file_path", ""), old, new)
    if name == "Write":
        return "%s\n---\n%s" % (inp.get("file_path", ""), inp.get("content", ""))
    if name == "Read":
        return json.dumps(inp, ensure_ascii=False)
    if name == "Agent":
        return "%s (%s)\n---\n%s" % (inp.get("description", ""), inp.get("subagent_type", ""), inp.get("prompt", ""))
    return json.dumps(inp, ensure_ascii=False, indent=1)


def tool_title(name, inp):
    d = inp.get("description") or inp.get("file_path") or inp.get("pattern") or ""
    if name == "Bash" and not d:
        d = inp.get("command", "").split("\n", 1)[0][:100]
    return ("%s: %s" % (name, d)).replace("\n", " ").replace("**", "")


def main(src, dst):
    entries, results = [], {}
    for line in open(src, encoding="utf-8"):
        try:
            o = json.loads(line)
        except ValueError:
            continue
        if o.get("type") not in ("user", "assistant") or not isinstance(o.get("message"), dict):
            continue
        entries.append(o)
        c = o["message"].get("content")
        if o["type"] == "user" and isinstance(c, list):
            for b in c:
                if isinstance(b, dict) and b.get("type") == "tool_result":
                    results[b.get("tool_use_id")] = b

    out, last, ncalls = ["# Chatverlauf: Three.js Manhattan model\n"], None, 0
    for o in entries:
        c = o["message"].get("content")
        if o["type"] == "user":
            parts = [c] if isinstance(c, str) else [b for b in (c or []) if isinstance(b, dict)]
            texts = []
            for b in parts:
                if isinstance(b, str):
                    texts.append(b)
                elif b.get("type") == "text":
                    texts.append(b.get("text", ""))
                elif b.get("type") == "image":
                    texts.append("[Bild: %s]" % b.get("source", {}).get("media_type", "image"))
            text = "\n".join(texts)
            m = re.search(r'<agent-message from="([^"]*)">(.*?)</agent-message>', text, re.S)
            if m:
                body = re.sub(r"^\[Subagent hand-back\][^\n]*\n", "", m.group(2).strip())
                out.append("\n## Message from `%s` to `%s`\n\n%s\n\n%s\n" % (m.group(1), "session", stamp(o), body))
                last = "msg"
                continue
            text = HOOK.sub("", REM.sub("", text)).strip()
            if not text:
                continue
            out.append("\n## User\n\n%s\n\n%s\n" % (stamp(o), text))
            last = "user"
        else:
            for b in c if isinstance(c, list) else []:
                if not isinstance(b, dict):
                    continue
                if b.get("type") == "text" and b.get("text", "").strip():
                    if last != "assistant":
                        out.append("\n## Assistant\n\n%s\n" % stamp(o))
                        last = "assistant"
                    out.append("\n%s\n" % b["text"].strip())
                elif b.get("type") == "tool_use":
                    if last != "assistant":
                        out.append("\n## Assistant\n\n%s\n" % stamp(o))
                        last = "assistant"
                    ncalls += 1
                    r = results.get(b.get("id"))
                    status = "Completed" if r and not r.get("is_error") else ("Failed" if r else "Kein Ergebnis")
                    name, inp = b.get("name", "?"), b.get("input", {}) or {}
                    out.append("\n**Tool Call: %s**\nStatus: %s\n\nEingabe:\n%s\n" % (tool_title(name, inp), status + " " + stamp(o, True), fence(tool_input(name, inp))))
                    if r is not None:
                        out.append("\nTerminal:\n%s\n" % fence(result_text(r.get("content"))))
    text = redact("\n".join(out) + "\n")
    open(dst, "w", encoding="utf-8").write(text)
    print(len(entries), "Eintraege,", ncalls, "Tool Calls,", len(results), "Ergebnisse,", len(text), "Zeichen")


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
