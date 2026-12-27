# Editing patterns

Use these to diagnose a specific problem. A pattern is a prompt to check meaning and intent, never a verdict about authorship. The response and scope rules live in [SKILL.md](SKILL.md). Numbers 1 through 26 retain their original topics from the local copy of [Humanizer v4.0.0](https://github.com/blader/humanizer/tree/v4.0.0), adapted here with examples and exceptions. The catalog also incorporates the editing principles of [No AI Slop](https://github.com/petergyang/no-ai-slop).

Use the least intrusive fix. Respect ordinary chat, quotations, technical terms, labels, titles, examples under discussion and requested templates. Weak clues such as a fragment, punctuation choice or single formal word rarely justify changing a passage. Check the paragraph and the reader’s context. Examples below illustrate possible edits, never facts to import.

## A. Staging instead of stating

### 1. Binary contrasts and negative lists
“Not a pilot. Not a demo. A launch.” can become “We launched.” Keep both sides if they correct a real misunderstanding or identify choices that matter. A warning that only administrators can undo an action may depend on an explicit exclusion.

### 2. One-line closers and dramatic fragments
“Uploads now resume automatically. That’s the real win.” End after “automatically.” Keep a final line that changes the decision or carries a genuine pause. A row of fragments can belong in dialogue.

### 3. Faux insights and profound endings
“Patience is the currency of leadership” is usually a verdict looking for evidence. Use an existing decision or consequence, or stop at the preceding concrete point. Preserve a genuinely personal image or an attributed saying.

### 4. Staged openings and reveals
“Here’s the surprising thing about the migration. It took six minutes.” becomes “The migration took six minutes.” Cut dramatic colon reveals, pretend candor and claims that everyone misses the point. Keep a real warning or setup that earns the next sentence.

### 5. Arguing with no one
“You might think we need to start over. We can keep the current design.” If no reader raised that concern, keep the second sentence. Answer a real objection or a plausible decision the reader must weigh.

## B. Rhythm and syntax

### 6. Forced groups of three
“Speed, pace and velocity” may name one idea. Say it once. Three distinct requirements, measurements or examples can all be necessary. Restore anything lost while shortening a list.

### 7. Repeated openings
“The team reviewed the patch. The team approved the patch.” can become “The team reviewed and approved the patch.” Keep parallel structures when the reader compares alternatives or the writer deliberately repeats a phrase.

### 8. Dashes as the default connector
Use a sentence break, comma or parentheses if that reflects the relationship. Keep an existing range such as `15–20 ms`, a CLI switch such as `--dry-run`, proper names, exact quotes and a sample’s deliberate punctuation.

### 9. Stacked qualifiers
“Could potentially be delayed” can become “could be delayed.” Keep an actual constraint, confidence interval, safety condition or genuine uncertainty. “Only under load” and “probably” answer different questions.

### 10. Hyphenation by habit
“A well-documented process” can become “the process is well documented” when recast. Respect fixed compounds, local conventions, names and technical identifiers.

### 11. Passive voice and missing subjects
“A decision was made” can become “The panel decided” only when the panel is known to have decided. Keep the passive when the actor is unknown or the outcome is what matters. Prefer a direct verb over a padded noun phrase.

## C. Inflation and authority

### 12. Stock vocabulary and empty modifiers
Watch for clusters. Test what words contribute before deleting them. The old watchlist includes *delve, foster, leverage, utilize, facilitate, empower, streamline, robust, cutting-edge, paradigm shift, game changer, this is huge, this changes everything, tapestry, realm, beacon, multifaceted, meticulous, intricate, paramount, transformative, elevate, embark, supercharge, harness* and *ever-evolving*.

“Utilize the settings menu” usually means “Use the settings menu.” A term of art, literal usage, deliberate emphasis or proper name takes priority. Preserve “the beacon interval” and “a foster parent.” Words such as *actually, honestly, just, simply, literally* and *really* may signal a correction, time, emphasis or personality. Check before cutting.

### 13. Inflated significance
“The new office marks a pivotal moment in the company’s journey” may only establish that the company opened an office. Say what happened. Keep a supported milestone such as a first opening in a country.

### 14. Vague association
“Linked to the research group” leaves the role uncertain. Use “founded” or “funded” only when the source says which. If the relationship matters and remains unknown, flag the ambiguity without guessing.

### 15. Shallow explanatory tails
“The team added export, showcasing its commitment to quality.” End at the feature unless the source supplies a real consequence. Keep a participle that explains a verified mechanism or outcome.

### 16. Sales language
“A breathtaking, must-see destination” can usually lose its superlatives. Use supplied features the reader can evaluate. Preserve an actual opinion in a review or a supported benefit in a pitch.

### 17. Borrowed authority
“Researchers agree” needs an identifiable source and the scope of that agreement. Flag missing attribution when the assertion matters. Preserve quotes and cited positions, even when disputed. A list of outlets alone rarely tells the reader what anyone found.

### 18. Overworked verbs
“Serves as the main entrance” usually means “is the main entrance.” Keep “serves as” if it describes a temporary or secondary role. Prefer “decided” to “made a decision” when the actor is unchanged.

## D. Formatting

### 19. Decorative bold and labels
Remove attention-grabbing emphasis repeated on every item. Retain navigational labels, meaningful categories, exact UI text, accessible headings and distinctions needed to interpret values.

### 20. Decorative headings
Use a heading that helps the reader find the next subject. Remove redundant titles and repeated ornament. Preserve intentional casing, established brand styling and the user’s required template.

### 21. Quotation conventions
Match the writer’s convention outside protected spans. Preserve exact punctuation inside quotations, code, field values and localized text. A curly quote alone is not an editing problem.

## E. Leftovers from chat and drafting

### 22. Chatbot residue
Remove “Certainly, here is your draft” and unrequested follow-up offers from finished copy. A genuine salutation, apology or “let me know” addressed to the recipient can belong.

### 23. Knowledge disclaimers and guesses
Replace speculation with what is known. “No date was supplied, so it probably starts next week” can become “The start date is unknown.” Keep a meaningful as-of date, evidence limit or disclosure.

### 24. Headings echoed by the opening line
Under “Deployment steps”, skip “The following steps describe deployment.” Start with the first prerequisite or action. Keep an opening sentence that defines scope.

### 25. Writing about the document
Cut obvious descriptions of page order, the drafting process and remarks telling the reader what to notice. Keep a convention the reader cannot infer, source credits, methodological limitations and change history in a release note.

## F. Audience

### 26. Re-explaining shared context
In a reply, answer the open question and include only support that might change the decision. A stand-alone ticket may need the complete reproduction path. Check what the recipient has actually seen.

## G. Meaning and voice across a draft

### 27. Strengthening a commitment
“We can review a refund request tomorrow” cannot promise a refund tomorrow. Preserve the action, who controls it, any conditions and when an answer is due.

### 28. Converting sequence to cause
“Disconnects started after the change” establishes timing. A causal explanation needs its own evidence. Keep a hypothesis visibly tentative.

### 29. Missing evidence treated as proof
“No response appears in the trace” describes a trace. Keep the observation tied to the instrument. A missing record can have several explanations.

### 30. Details reassigned during compression
An edit can retain every figure yet swap the groups they describe. Trace each count back to its denominator, condition, time and citation. Restore labels where removing them creates ambiguity.

### 31. Credit or blame shifted
“Supported the rollout” and “led the rollout” describe different roles. Preserve attribution and collective ownership. Do not assign responsibility to make a sentence active.

### 32. Voice sample leaking into content
A sample can teach a direct opening or a warm close. A person, event, location or opinion unique to it must stay out of the new draft.

### 33. Terminology drift
Repeatedly changing “workspace” to “project” and then “team space” can invent three product concepts. Use the source’s exact term. Respect a real difference between two entities.

### 34. Repeated paragraph formulas
Several sections may each open with a question, introduce three examples and repeat a verdict. Remove the redundant moves. Keep the same order across test steps or comparable options when it helps scanning.

### 35. False intimacy or simulated voice
Adding invented struggles, slang, conspicuous typos or praise can misrepresent the writer. Keep real emotion and personal asides. Never make up a memory or imply a relationship.

### 36. Unrequested language or register change
Check whether polishing changed a polite request into an order, switched a regional variety or removed intentional mixed language. Follow the writer’s context and requested locale. A translation or localization request may specifically authorize a change.
