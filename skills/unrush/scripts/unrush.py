#!/usr/bin/env python3
"""Hold back edits while the user's last message is only a question.

Called by the agent's hooks with JSON on stdin. Python 3.8+, no dependencies.
Nothing the user writes is stored, only whether it was a question.
"""
import hashlib
import json
import os
import re
import sys
import tempfile
import time

QUESTION = re.compile(
    r"^(?:(?:and|but|so|ok|okay|hey|hi|hmm|wait|btw|also|just curious|quick question|question)[\s,:.]+)*"
    r"(?:why|what|what's|whats|how|how's|where|when|which|who|is|isn't|are|aren't|was|were|do|does|doesn't|did|didn't|"
    r"should|shouldn't|would|wouldn't|will|won't|has|have|any idea|"
    r"ليش|لماذا|شنو|شنوا|ما|ماذا|شلون|كيف|وين|أين|اين|هل|منو|من|شوكت|متى|يا|أي|شكد|كم|ليه|ازاي|إزاي|فين|ايه|إيه|شو)\b", re.I)
# Arabic questions often have no question word, and English ones can end in "right?".
OTHER_SIGNS = re.compile(r"[\u0621-\u064a]|\b(?:right|correct|no|huh)\W*$", re.I)
# Questions in form, requests in meaning.
REQUEST = re.compile(
    r"\b(?:can|could|would|will|won't) (?:you|we)\b|\bplease\b|\bpls\b|\bgo ahead\b|\blet'?s\b|\bhow about\b|"
    r"\bwhy (?:don't|not)\b|\bi (?:want|need|would like|'d like)\b|\bmake (?:it|sure|the)\b|"
    r"(?:^|[.!?\n;,]\s*|\b(?:and|then|so) )(?:then |just |now |also )?(?:fix|add|change|update|remove|delete|rename|"
    r"implement|write|create|refactor|replace|move|apply|do|build|edit|set|use|run|install|speed|clean|try|turn|put|convert|keep|drop|undo|revert|improve|handle|correct|solve|"
    r"rewrite|simplify|extract|split|merge|commit|push|deploy|start|continue|proceed)\b|"
    r"\bممكن\b|\bتكدر\b|\bتقدر\b|\bرجاء|\bاريد|\bأريد|\bسوي|\bصلح|\bعدل|\bغير\b|\bضيف|\bاضف|\bأضف|\bاحذف|\bشيل|\bاكتب|\bخلي", re.I)
PATCH_FILE = re.compile(r"^\*\*\* (?:(?:Add|Update|Delete) File|Move to): (.+?)\s*$", re.M)
NOTE = ("unrush: the user's message is a question. Answer it and leave the project's files as they are. "
        "If a change would help, describe it and ask whether to make it.")


def only_a_question(text):
    text = re.sub(r"```.*?```|`[^`]*`|\"[^\"\n]*\"|<[^>]+>.*?</[^>]+>", " x ", text, flags=re.S).strip()
    if not text or text.startswith("/") or not re.search(r"[?؟]", text):
        return False
    sentences = [s.strip() for s in re.split(r"(?<=[.!?؟])\s+|\n+", text) if s.strip()]
    asks = any(re.search(r"[?؟]\W*$", s) and (QUESTION.match(s) or OTHER_SIGNS.search(s)) for s in sentences)
    return asks and not REQUEST.search(text)


def state_file(event):
    key = hashlib.sha256(str(event.get("session_id") or "none").encode()).hexdigest()[:24]
    return os.path.join(tempfile.gettempdir(), "unrush", key)


def forget_old(folder):
    for name in os.listdir(folder):
        path = os.path.join(folder, name)
        if time.time() - os.path.getmtime(path) > 7 * 86400:
            os.remove(path)


def inside(event, path):
    root = os.path.realpath(event.get("cwd") or os.getcwd())
    full = os.path.realpath(os.path.join(root, path))
    try:
        return os.path.commonpath([os.path.normcase(root), os.path.normcase(full)]) == os.path.normcase(root)
    except ValueError:  # another drive on Windows
        return False


def main():
    for stream in (sys.stdout, sys.stderr):
        stream.reconfigure(encoding="utf-8")
    event = json.loads(sys.stdin.buffer.read().decode("utf-8") or "{}")
    path = state_file(event)
    if event.get("hook_event_name") == "UserPromptSubmit":
        if only_a_question(event.get("prompt") or ""):
            os.makedirs(os.path.dirname(path), exist_ok=True)
            forget_old(os.path.dirname(path))
            open(path, "w").close()
            print(NOTE)
        elif os.path.exists(path):
            os.remove(path)
    elif event.get("hook_event_name") == "PreToolUse" and os.path.exists(path):
        given = event.get("tool_input") or {}
        if event.get("tool_name") == "apply_patch":  # Codex
            targets = PATCH_FILE.findall(given.get("command") or "")
        else:
            targets = [given.get("file_path") or given.get("notebook_path") or ""]
        if any(t and inside(event, t) for t in targets):
            print("Held back. " + NOTE + " Do not make the change another way, such as through the shell.",
                  file=sys.stderr)
            return 2
    return 0


if __name__ == "__main__":
    try:
        sys.exit(main())
    except (OSError, ValueError) as e:
        print("unrush: %s" % e, file=sys.stderr)
        sys.exit(1)
