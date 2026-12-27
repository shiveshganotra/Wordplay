# Wordplay

**Write with AI. Sound like yourself.**

Wordplay is a skill that humanizes AI-generated writing from the first line to the last. It cuts canned openings and needless recaps, breaks up repetitive sentence patterns and replaces inflated language with words you’d actually use. It keeps your facts, your humor and the turns of phrase that make the writing yours.

[How it works](#how-wordplay-edits-a-team-update) · [36 patterns](#how-wordplay-edits-ai-assisted-writing) · [Example requests](#try-an-edit-a-review-or-a-new-draft) · [Installation](#installation) · [Credits](#credits)

## How Wordplay edits a team update

<picture>
  <source media="(max-width: 680px)" srcset="docs/wordplay-edit-mobile.svg">
  <img src="docs/wordplay-edit.svg" width="100%" alt="Wordplay cuts the opening, changes “currently targeting” to “aiming” and keeps Legal’s approval as a condition. The revised update reads “We’re aiming to launch on Friday if Legal signs off.”">
</picture>

“Aiming” tells the team that Friday is still a target. “If” makes it clear the launch depends on Legal’s approval.

<details>
<summary>Try the example yourself</summary>

Ask Wordplay to turn this fictional draft into a one-sentence team update.

> I wanted to share a quick update. We are currently targeting a Friday launch, contingent upon approval from Legal.

One possible edit

> We’re aiming to launch on Friday if Legal signs off.

</details>

## How Wordplay edits AI-assisted writing

Wordplay draws on [36 recurring patterns](skills/wordplay/patterns.md) in seven groups. It picks the ones that fit the draft and checks what the writer meant before changing a word. Even a word as small as “just” can change the timing of a message.

<picture>
  <source media="(max-width: 680px)" srcset="docs/patterns-mobile.svg">
  <img src="docs/patterns.svg" width="100%" alt="The 36 patterns cover staging, rhythm, inflated claims, formatting, drafting leftovers, audience, and meaning and voice. Pattern 12 cuts “just” from “Just click Save” but keeps it in “I just got your message” because it tells us when.">
</picture>

[Explore all 36 patterns with examples](docs/patterns.md) to see what Wordplay would change, flag or leave alone.

### How two patterns work together

Suppose a support agent writes, “We could potentially issue a credit after Finance reviews your request. We’ll update you by Friday.”

**Pattern 9** trims “could potentially” to “could.” **Pattern 27** keeps Friday attached to the update. The credit still depends on a review.

**Wordplay’s edit**  
We’ll update you by Friday. We could issue a credit after Finance reviews your request.

### Eight questions Wordplay asks before returning an edit

| Area | What the editor checks |
| --- | --- |
| [Evidence and commitments](skills/wordplay/references/accuracy.md) | Does the edit distinguish what someone saw, what they suspect and what they promised? |
| [Technical language](skills/wordplay/references/accuracy.md) | Are the units, commands, product labels, citations and terms such as *test harness* intact? |
| [Personal voice](skills/wordplay/references/voice.md) | Can you still hear the writer’s humor, doubts and deliberate rough edges? |
| [Audience](skills/wordplay/references/formats.md) | Can a colleague spot the decision they need to make without rereading the thread? |
| [Format](skills/wordplay/references/formats.md) | Does the format preserve what matters, like steps to reproduce a bug or a caveat that changes a slide’s headline? |
| [Rhythm and storytelling](skills/wordplay/references/voice.md) | Would cutting the recap let the example speak for itself? |
| [Language and region](skills/wordplay/references/languages.md) | Did the edit preserve regional spelling, politeness and intentional switches between languages? |
| [Final checks](skills/wordplay/eval.md) | Can the reader still draw the same conclusion and act on the same conditions? |

Wordplay can flag a phrase that sounds formulaic. It cannot tell you who wrote it or verify a claim against evidence it hasn’t seen.

## Try an edit, a review or a new draft

| Task | Example request | What you get |
| --- | --- | --- |
| Edit | Humanize this email. Keep the deadline conditional. | One revision with a brief change note. Ask for “copy only” to omit the note. |
| Review | Flag vague claims in this report without rewriting it. | Quoted passages, the issue in each one and a suggested fix. |
| Draft | Turn these notes into a two-line reply for the team. | The message itself, ready to send. |

Add the draft or notes to your request. For a voice match, include a short example of your own writing for a similar audience. Wordplay uses the sample for style and keeps its facts separate.

### Switch between different language styles

**Example request**  
Polish this message for the team. Keep the mix of languages and the polite tone.

**Draft**  
अगर room खाली हो तो क्या हम demo मंगलवार को रख सकते हैं?

**Wordplay**  
अगर room खाली हो, तो क्या हम मंगलवार को demo रख सकते हैं?

Wordplay moves “मंगलवार को” (“on Tuesday”) before “demo.” The message still asks whether the team can hold the demo on Tuesday if the room is free.

## Installation

### Try Wordplay in ChatGPT, Claude or Gemini

[Download the Wordplay ZIP](downloads/wordplay.zip?raw=true) and upload it as is. If you already have the repository, use `downloads/wordplay.zip` inside it.

| Tool / App | Where to upload the ZIP | How to use it |
| --- | --- | --- |
| [ChatGPT](https://help.openai.com/en/articles/20001066-skills-in-chatgpt) | **Plugins → Skills → Add → Upload from your computer**. | Type `@` and choose Wordplay. |
| [Claude](https://support.claude.com/en/articles/12512180-use-skills-in-claude) | **Plugins → Add → Upload plugin**. In the older layout, use **Customize → Skills → + → Create skill → Upload a skill**. | “Use Wordplay to humanize this draft.” |
| [Gemini](https://support.google.com/gemini/answer/17094296?hl=en) | **Skills → Create → Upload**. | Type `/` or `@`, depending on your interface, and choose Wordplay. |

Skill uploads depend on your account and workspace settings. For a single chat without skill uploads, paste the instructions from [SKILL.md](skills/wordplay/SKILL.md). Attach the [patterns](skills/wordplay/patterns.md), [final checks](skills/wordplay/eval.md) and any [guides](skills/wordplay/references) relevant to your draft.

### Set up Codex, Claude Code, Gemini CLI or GitHub Copilot CLI

Download and extract the repository. Copy the entire [`skills/wordplay`](skills/wordplay) folder into the personal or project directory for your tool. Back up an existing copy before replacing it.

| Tool / App | Personal directory | Project directory | How to use it |
| --- | --- | --- | --- |
| [Codex](https://learn.chatgpt.com/docs/build-skills) | `~/.agents/skills/` | `.agents/skills/` | Type `$wordplay` before your request. |
| [Claude Code](https://code.claude.com/docs/en/skills) | `~/.claude/skills/` | `.claude/skills/` | Start with `/wordplay`. |
| [Gemini CLI](https://geminicli.com/docs/cli/skills/) | `~/.agents/skills/` | `.agents/skills/` | Ask Gemini to use Wordplay and confirm activation when prompted. |
| [GitHub Copilot CLI](https://docs.github.com/en/copilot/how-tos/copilot-cli/customize-copilot/add-skills) | `~/.agents/skills/` | `.agents/skills/` | Mention `/wordplay` in your request. |

Codex, Gemini CLI and Copilot CLI can share a single copy. For a first install on macOS or Linux, run this from the repository root.

```sh
mkdir -p "$HOME/.agents/skills"
test ! -e "$HOME/.agents/skills/wordplay" && cp -R skills/wordplay "$HOME/.agents/skills/"
```

For Claude Code, use its own directory.

```sh
mkdir -p "$HOME/.claude/skills"
test ! -e "$HOME/.claude/skills/wordplay" && cp -R skills/wordplay "$HOME/.claude/skills/"
```

Both commands leave an existing Wordplay folder untouched. Start a new session after installation.

## Optional local checker

For a file edit, compare the original and revised text with Python 3. From the repository root, run the following command with your own UTF-8 files.

```sh
python3 skills/wordplay/scripts/check_edit.py original.md revised.md --term "Run tests"
```

The checker reports changes to numbers, quotes, code, links and other protected text. It also checks any exact terms you specify. An empty list means it found no differences in the items it checked. It can miss a number that stayed in the text but moved to the wrong claim.

The checker uses the Python standard library, reads files locally and makes no network calls. Its output can include excerpts from your files. The AI agent you use for writing handles prompts and drafts under its own data settings.

## Credits

Wordplay adapts [Peter Yang’s No AI Slop](https://github.com/petergyang/no-ai-slop) and [Siqi Chen’s Humanizer](https://github.com/blader/humanizer). Both MIT notices travel with the skill. The [full credits](CREDITS.md) explain what came from those projects and which other skills, writing guides and community discussions informed the design.
