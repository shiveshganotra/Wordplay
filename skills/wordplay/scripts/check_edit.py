#!/usr/bin/env python3
"""Report changes to protected text. This is a local, advisory comparison only."""
import argparse
from collections import Counter
import json
from pathlib import Path
import re


# Take whole code regions first, then mask them before scanning surrounding prose.
CODE = re.compile(
    r"(?ms)^[ \t]{0,3}(?P<f>`{3,}|~{3,})[^\n]*\n.*?^[ \t]{0,3}(?P=f)[ \t]*(?=\n|\Z)"
    r"|(?P<t>`+)[^`\n]+(?P=t)"
)
QUOTES = re.compile(
    r'''"[^"\n]+"|“[^”\n]+”|‘[^\n]*?’(?!\w)|«[^»\n]+»|「[^」\n]+」|(?<!\w)'[^'\n]+'(?!\w)'''
)
LINKS = re.compile(r"\]\(([^()\n]*(?:\([^()\n]*\)[^()\n]*)*)\)")
CITATIONS = re.compile(r"\[\d+(?:[,\s–-]+\d+)*\](?!\()")
URL = re.compile(r"https?://[^\s<>\]\"']*[^\s<>\]\"'.,;)!?]")
TICKET = re.compile(r"(?<!\w)[A-Z][A-Z0-9_]+-\d+\b")
AMOUNT = re.compile(
    r"(?<!\w)[+−-]?\d+(?:[.,:/–-]\d+)*"
    r"(?:[ \t]?(?:%|‰|°[CF]|(?:[kMGT]?Hz|[KMGT]i?B|[kMGT]?bps|dBm|dB|ms|ns|µs|μs|s|mV|V|mA|A|mm|cm|km|kg|g|h|m)\b))?"
)
TOKENS = re.compile(r"\{\{[^{}\n]+\}\}|\$\{[^{}\n]+\}|%(?:\d+\$)?[dsf]")
EMPHASIS = re.compile(r"\*\*[^*\n]+\*\*")


def protected(text):
    groups = {"code": [m.group(0) for m in CODE.finditer(text)]}
    prose = CODE.sub(" ", text)
    for name, pattern in (("quotation", QUOTES), ("link target", LINKS),
                          ("citation", CITATIONS), ("URL", URL), ("issue ID", TICKET),
                          ("value", AMOUNT), ("placeholder", TOKENS), ("bold label", EMPHASIS)):
        groups[name] = pattern.findall(prose)
    return groups


def compare(before, after, terms=(), exact=False):
    """Return differences, preserving occurrence counts but allowing reordering."""
    findings = []
    if exact and before != after:
        findings.append({"kind": "verbatim", "message": "Text changed"})
    left, right = protected(before), protected(after)
    for name in left:
        old, new = Counter(left[name]), Counter(right[name])
        if old != new:
            findings.append({"kind": name, "removed": dict(old - new), "added": dict(new - old)})
    for term in dict.fromkeys(terms):
        if not term:
            raise ValueError("Terms must be nonempty")
        old, new = before.count(term), after.count(term)
        if old != new:
            findings.append({"kind": "term", "text": term, "before": old, "after": new})
    return findings


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("original", type=Path)
    parser.add_argument("revision", type=Path)
    parser.add_argument("--term", action="append", default=[], help="Protect an exact string")
    parser.add_argument("--exact", action="store_true", help="Also flag any text change")
    args = parser.parse_args()
    try:
        result = compare(args.original.read_bytes().decode("utf-8"),
                         args.revision.read_bytes().decode("utf-8"), args.term, args.exact)
    except (OSError, ValueError) as exc:
        parser.error(str(exc))
    print(json.dumps(result, indent=2, ensure_ascii=False))
    return int(bool(result))


if __name__ == "__main__":
    raise SystemExit(main())
