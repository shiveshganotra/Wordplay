# Credits and sources

[Back to Wordplay](README.md)

Wordplay began as a combined editing skill. These are the two projects whose material it adapts directly.

| Source | What Wordplay adapted | Notice in this repository |
| --- | --- | --- |
| [No AI Slop](https://github.com/petergyang/no-ai-slop/blob/main/skills/no-ai-slop/SKILL.md) by Peter Yang | The distinction between editing and reviewing, the emphasis on small changes and the checks for stock phrases and empty framing. | [MIT, © 2026 Peter Yang](skills/wordplay/no-ai-slop-LICENSE.txt) |
| [Humanizer v4.0.0](https://github.com/blader/humanizer/blob/v4.0.0/SKILL.md) by Siqi Chen | The subjects and numbering of the first 26 patterns, including exceptions for informal speech, formatting and the reader’s existing context. | [MIT, © 2025 Siqi Chen](skills/wordplay/patterns-LICENSE.txt) |

The [Humanizer v5 notes](https://github.com/blader/humanizer/releases/tag/v5.0.0) also informed the treatment of quotations and intent. Wordplay keeps its own response formats and requires support for added facts. Its catalog extends the original 26 topics with ten more, covering changes in meaning, attribution, terminology, rhythm and voice.

## Writing skills and guides

The following projects informed specific decisions during the redesign. The links credit their authors and make their approaches easy to explore. Wordplay runs without installing these projects.

| Editing decision | References |
| --- | --- |
| Limit an edit to the passage requested. Explain a problem without replacing the whole draft. | [Marketing Skills • Copy Editing](https://github.com/coreyhaines31/marketingskills/blob/main/skills/copy-editing/SKILL.md), [Red Pen](https://github.com/richtabor/agent-skills/blob/main/skills/red-pen/SKILL.md), [WRITING.md](https://github.com/Anbeeld/WRITING.md/blob/main/skills/writing/SKILL.md) |
| Keep promises, contingencies and deadlines at their original strength. | [Work Humanizer](https://github.com/phuryn/work-humanizer/blob/main/skills/work-humanizer/SKILL.md), [codxt Humanizer](https://github.com/codxt/humanizer) |
| Preserve measurement context, uncertainty, citations and the distinction between a simulation and an observation. | [Oskarhn Humanizer](https://github.com/Oskarhn/humanizer), [Academic Voice Editor](https://github.com/ght12a/academic-voice-editor) |
| Learn from the writer’s own corrections. Separate audience-specific habits from incidental facts. | [Personal Voice Capture](https://github.com/eranshir/personal-voice-capture), [Write Like Me by shyam-ganapathy](https://github.com/shyam-ganapathy/write-like-me), [milock Humanizer](https://github.com/milock/humanizer), [Voice Builder](https://github.com/social-media-skills/skills/blob/main/skills/voice-builder/SKILL.md) |
| Flag missing evidence. Keep purposeful pauses and read for rhythm across paragraphs. | [de-slop](https://github.com/isatimur/de-slop), [Writing Cadence](https://github.com/msimchowitz/writing-skills/blob/main/for-agents/writing-cadence/SKILL.md), [Novel Writing](https://github.com/wgwtest/novel-writing) |
| Keep observed and expected behavior separate. Write enough context for future readers. | [GitHub Bug Reproduction Brief](https://github.com/github/awesome-copilot/blob/main/skills/bug-reproduction-brief/SKILL.md), [Mozilla’s bug guide](https://github.com/mozilla-firefox/firefox/blob/main/docs/contributing/filing-good-bugs.md), [Cloudflare’s prose skill](https://github.com/cloudflare/computer/blob/main/.agents/skills/prose/SKILL.md) |
| Match updates and long documents to the reader’s decisions and prior knowledge. | [Stakeholder Update](https://github.com/anthropics/knowledge-work-plugins/blob/main/product-management/skills/stakeholder-update/SKILL.md), [Internal Comms](https://github.com/anthropics/skills/blob/main/skills/internal-comms/examples/3p-updates.md), [Document Coauthoring](https://github.com/anthropics/skills/blob/main/skills/doc-coauthoring/SKILL.md) |
| Use the interface’s exact vocabulary and tell readers what they can do next. | [Writing User Docs](https://github.com/callstackincubator/agent-skills/blob/main/skills/writing-user-docs/SKILL.md), [Microsoft’s app writing guide](https://github.com/MicrosoftDocs/windows-dev-docs/blob/docs/hub/apps/design/style/writing-style.md) |
| Judge idiom within the target language and preserve regional usage. | [Humanizer ZH](https://github.com/ai-zixun/humanizer-zh/blob/main/README.en.md), [Oskarhn Humanizer](https://github.com/Oskarhn/humanizer) |

## Tooling and evaluation

- [Vale](https://github.com/vale-cli/vale), [its Google style tests](https://github.com/vale-cli/Google), [Slopless](https://github.com/berelevant-ai/slopless), [proselint](https://github.com/amperser/proselint) and [alex](https://github.com/get-alex/alex) informed the decision to keep text checks local and advisory. Wordplay’s Python checker has no dependency on these tools.
- [Hiro Inagawa’s Write Like Me](https://github.com/Hiro-Inagawa/write-like-me), [Humanize Writing’s validation notes](https://github.com/AshwinSathian/humanize-writing-skill/blob/main/skills/humanizing-writing/reference/validation-note.md), [Anthropic’s Skill Creator](https://github.com/anthropics/skills/blob/main/skills/skill-creator/SKILL.md) and [de-slop](https://github.com/isatimur/de-slop) informed the comparison design, including cases where good writing should stay unchanged.
- [Stop Slop](https://github.com/hardikpandya/stop-slop) and [Awesome Anti-Slop](https://github.com/s04/awesome-anti-slop) helped organize the research and find other approaches to editing.
- [OpenAI’s Skill Creator](https://github.com/openai/skills/blob/main/skills/.system/skill-creator/SKILL.md) guided packaging and independent testing. The [comparison page](docs/comparison.html) embeds [Public Sans](https://github.com/uswds/public-sans) with its SIL Open Font License notice.

## Community discussions

The testing ideas came in part from public discussions about everyday writing problems. The prompts in the comparison are original fictional examples. These discussions are useful context, not independent validation of the results.

- [How much to edit](https://www.reddit.com/r/Copyediting/comments/13sqiuh), [unwanted rewording](https://www.reddit.com/r/ChatGPT/comments/1pxxm1f), [formulaic reports](https://www.reddit.com/r/codex/comments/1xbu8cv/is_there_a_skill_or_method_to_make_codex_write_in/) and [humanizer patterns](https://www.reddit.com/r/ClaudeAI/comments/1s3i8nc/the_humanizer_a_claude_skill_that_catches_ai/).
- [Learning from revisions](https://www.reddit.com/r/ClaudeAI/comments/1w51sr0), [voice across channels](https://www.reddit.com/r/claudeskills/comments/1wq9glp), [keeping examples separate from content](https://www.reddit.com/r/ClaudeAI/comments/1sds3gj/modifying_bladerhumanizer_to_mimic_personal/) and [inferring style from samples](https://www.reddit.com/r/PromptEngineering/comments/1vugamo/stop_describing_your_tone_to_an_ai_writing_tool/).
- [Passive voice](https://www.reddit.com/r/technicalwriting/comments/187m52g), [terminology drift](https://www.reddit.com/r/technicalwriting/comments/1vtf6t1), [release notes](https://www.reddit.com/r/technicalwriting/comments/1gmqgwn), [reproducible bug reports](https://www.reddit.com/r/QualityAssurance/comments/rrbacl) and [missing test evidence](https://www.reddit.com/r/softwaretesting/comments/1f6iirv).
- [Technical explanations for other teams](https://www.reddit.com/r/ExperiencedDevs/comments/16f4tqw), [leadership updates](https://www.reddit.com/r/projectmanagement/comments/1sojur7), [writing as a senior contributor](https://www.reddit.com/r/ProductManagement/comments/1ihv06j) and [executive presentations](https://www.reddit.com/r/projectmanagement/comments/1f51yej).
- [Customer email tone](https://www.reddit.com/r/CustomerSuccess/comments/1gpbr9j), [helpful error messages](https://www.reddit.com/r/uxwriting/comments/1knw6h9), [editing thin copy](https://www.reddit.com/r/copywriting/comments/1wm45eq/how_to_edit_ai_copy/), [brand voice](https://www.reddit.com/r/copywriting/comments/1s5z35n) and [keeping the brand recognizable](https://www.reddit.com/r/content_marketing/comments/1ugegtz/how_do_you_keep_ai_content_actually_sounding_like/).
- [Impact without numbers](https://www.reddit.com/r/resumes/comments/1serj3b), [incorrect résumé claims](https://www.reddit.com/r/Resume/comments/1xlm1lq/if_youve_used_ai_to_tailor_your_cv_did_it_ever/) and [useful performance feedback](https://www.reddit.com/r/womenintech/comments/1pqyi0l).
- [Reading aloud](https://www.reddit.com/r/writing/comments/1ixt5ia), [listening for rhythm](https://www.reddit.com/r/WritingWithAI/comments/1vnyc2a), [spoken dialogue](https://www.reddit.com/r/Screenwriting/comments/1s7mphx), [distinct character voices](https://www.reddit.com/r/writers/comments/1vo0s02) and [translations that sound natural](https://www.reddit.com/r/TranslationStudies/comments/1q7uuya/when_a_translation_is_correct_but_still_feels/).
