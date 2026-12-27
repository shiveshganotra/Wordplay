# Private final review

Use the relevant checks. Skip inapplicable checks. Compare with the actual source and fix any failures before returning the work. Keep the review private unless requested. The response rules are in [SKILL.md](SKILL.md).

## Meaning and scope

1. Did the revision stay inside the requested task and preserve untouched passages?
2. Can every added assertion be traced to an authorized source?
3. Does each essential claim still have its actor, action and object?
4. Are the writer’s opinion, degree of certainty and attribution intact?
5. Did requirements, conditions, negations, exclusions and deadlines survive?
6. Are observations, hypotheses, simulations and measured results still distinct?
7. Are measurements, units, denominators, precision and periods still paired correctly?
8. Are rankings, comparisons, timing, ties and simultaneous events intact?
9. Do claims keep their own citations and quotes?
10. Are names, technical terms, labels, direct quotes and machine-readable content intact?
11. Are missing facts still unknown, with no invented ownership or supporting detail?

## Voice and structure

12. Does this sound like the writer addressing this recipient?
13. Are the sample’s facts and other people’s voices absent unless separately supplied as content?
14. Did genuine uncertainty, humor, warmth, urgency and deliberate informality survive?
15. Did the edit preserve regional choices, politeness, script and intentional code-switching?
16. Are strong sentences and clear clean passages still recognizable or unchanged?
17. Does the opening serve this reader without discarding useful setup?
18. Does each paragraph add something, with natural transitions and purposeful pacing?
19. Are repeated openings and lists serving meaning or intentional rhythm?
20. Where a direct verb helps, is responsibility still accurate?
21. Have empty promotional claims, staged contrasts, commentary, filler and recap endings been addressed without losing information?
22. Do typography, punctuation and formatting serve the medium and the writer’s preferences?
23. Does the document work in its destination, including links, section references and context needed outside the thread?

## Response

24. For routine writing, is the requested result free of editing commentary?
25. For an explicit edit, is there one revision and an accurate short change note when the format calls for it?
26. For Detect, are quotations, issue names and concise suggestions accurate, with no rewrite, scoring or authorship inference?
27. Could the reader take the intended next step without relying on a hidden assumption?
28. Would another edit leave a clean passage alone?

## Optional local comparison

For a prose file with numbers, quotes, markup, or exact terms, compare the original body with the proposed body before delivery when local execution is available. Exclude any change report. Run from the skill directory, using actual UTF-8 file paths:

```sh
python3 scripts/check_edit.py original.md revised.md --term 'Run diagnostics' --term 'AP-7'
```

Repeat `--term` for exact strings such as interface labels and product names. Use `--exact` when no changes at all are expected. For text already in memory, `compare(before, after, terms=(), exact=False)` returns the findings without writing files. Avoid saving sensitive material solely to run this check.

Exit 0 means no mechanical differences were flagged, 1 means inspect the JSON findings, 2 means a usage or file error. Compare the highlighted changes with the request. A valid intentional change may be acceptable. This utility uses only the Python standard library, makes no network requests and never rewrites text. It recognizes common Markdown and quotation forms, not every syntax. It cannot prove correct attribution, detect swapped measurements in every case or judge voice. Always complete the meaning checks above.
