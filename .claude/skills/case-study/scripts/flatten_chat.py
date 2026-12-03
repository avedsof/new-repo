#!/usr/bin/env python3
"""Flatten a Telegram chat export (result.json) into a readable transcript.

Usage: python3 -I flatten_chat.py <result.json> <out.txt>

- Keeps only real messages, one line each: [date] author: text <attachment>.
- Redacts anything that looks like a secret: lines after login/password hints,
  password-like tokens, one-time codes and IPs. Emails are kept (they carry no access)
  but credential pairs (email followed by a password) are redacted.
- Prints a short summary (message count, date range, authors) to stdout.
"""
import json
import re
import sys
from collections import Counter

SECRET_HINT = re.compile(r"(pass(word)?|пароль|login|логін|token|api[ _-]?key|secret|код)\s*[:=]", re.I)
# Long mixed strings with symbols/digits: typical generated passwords and keys.
PASSWORD_LIKE = re.compile(r"(?<!\S)(?!https?://)(?=\S*[A-Za-z])(?=\S*\d)(?=\S*[^\w\s/.:@-])\S{10,}(?!\S)")
API_KEY_LIKE = re.compile(r"\b(sk|pk|rk|whsec|ghp|xox[bp])_[A-Za-z0-9_]{12,}\b")
# Long tokens mixing upper, lower and digits with no symbols: keys, passwords, DKIM data.
HIGH_ENTROPY = re.compile(r"(?<![\w/.:-])(?!https?://)(?=[A-Za-z0-9+/=]*[a-z])(?=[A-Za-z0-9+/=]*[A-Z])(?=[A-Za-z0-9+/=]*\d)[A-Za-z0-9+/=]{16,}(?![\w/.-])")
# A line that is only a one-time or verification code (digits, or caps mixed with digits).
OTP = re.compile(r"^\s*(\d{4,8}|(?=[A-Z0-9]*\d)(?=[A-Z0-9]*[A-Z])[A-Z0-9]{5,10})\s*$")
IPV4 = re.compile(r"\b(?:\d{1,3}\.){3}\d{1,3}\b")


def text_of(msg):
    t = msg.get("text", "")
    if isinstance(t, str):
        return t
    return "".join(p if isinstance(p, str) else p.get("text", "") for p in t)


def redact(text):
    out = []
    lines = text.splitlines()
    for i, line in enumerate(lines):
        if SECRET_HINT.search(line):
            line = SECRET_HINT.split(line)[0] + "[REDACTED CREDENTIAL]"
        line = API_KEY_LIKE.sub("[REDACTED KEY]", line)
        line = PASSWORD_LIKE.sub("[REDACTED]", line)
        line = HIGH_ENTROPY.sub("[REDACTED]", line)
        line = IPV4.sub("[IP]", line)
        if OTP.match(line):
            line = "[REDACTED CODE]"
        out.append(line)
    return "\n".join(out)


def main(src, dst):
    data = json.load(open(src, encoding="utf-8"))
    msgs = [m for m in data.get("messages", []) if m.get("type") == "message"]
    authors = Counter(m.get("from") for m in msgs)
    with open(dst, "w", encoding="utf-8") as out:
        out.write(f"# {data.get('name', 'chat')}\n\n")
        for m in msgs:
            body = redact(text_of(m).strip())
            att = m.get("file_name") or m.get("media_type") or ("photo" if m.get("photo") else "")
            if not body and not att:
                continue
            line = f"[{m['date'][:16]}] {m.get('from')}: {body}"
            if att:
                line += f" <{att}>"
            out.write(line + "\n")
    if msgs:
        print(f"{len(msgs)} messages, {msgs[0]['date'][:10]} to {msgs[-1]['date'][:10]}")
    print("Authors:", ", ".join(f"{a} ({n})" for a, n in authors.most_common()))
    print("Written to", dst)


if __name__ == "__main__":
    if len(sys.argv) != 3:
        sys.exit(__doc__)
    main(sys.argv[1], sys.argv[2])
