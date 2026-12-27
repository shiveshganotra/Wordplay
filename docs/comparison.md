# Wordplay in practice

[Back to Wordplay](../README.md) · [Interactive comparison](comparison.html)

The two columns show answers to the same prompt. **Earlier** is a custom editing skill built from No AI Slop and Humanizer. **Wordplay** is the upgraded version, named after the comparison ran. The screenshots come from the comparison page with updated labels. All prompts, answers and reviewer decisions are unchanged. People and situations in the examples are fictional.

To use the [interactive report](comparison.html), download the repository and open `docs/comparison.html` in a browser. Select a case or filter by which answer the reviewer preferred. The report includes all 24 pairs.

## 1. Keep a claim within the evidence

The shorter phrase “that change” matters. A prediction can remain untested even if someone has already measured the baseline.

![Case 04. The two responses keep the prediction and citation. The reviewer preferred Wordplay’s narrower caveat.](screenshots/comparison.png)

## 2. Review the claim without rewriting it

A sentence about an unnamed group of experts contains three separate problems. The review points to the unsupported consensus, vague description and sweeping prediction. The writer decides what to substantiate or cut.

![Case 11. Wordplay quotes three phrases and gives an individual fix for each.](screenshots/review.png)

## 3. Know when to stop

A teammate asking for ten minutes probably doesn’t need a formal greeting or a complete sentence. Both versions kept the lowercase message intact.

![Case 08. Both editors leave a brief chat message unchanged.](screenshots/chat.png)

## 4. Protect the parts that have to work

A command, a button label and a link can all look like ordinary prose. Here the only thing worth removing was the opening adverb.

![Case 16. Both versions preserve the command, Run tests label and setup link.](screenshots/technical.png)

## 5. Switch between different language styles

The writer switches between Hindi and English. Both responses keep the request conditional and polite. The reviewer preferred Wordplay’s word order.

![Extra case A. Both answers preserve Hindi and English in a question about moving a demo to Tuesday.](screenshots/languages.png)

## 6. Where the earlier version did better

The word “it” could refer to a suspected driver issue or the observed disconnects. The earlier version used “them” to point back to the disconnects. Wordplay left that ambiguity in place.

![Case 05. The reviewer preferred the earlier wording because it clarified what the team could not reproduce.](screenshots/earlier.png)

## How we compared the responses

| Set | Earlier passed | Wordplay passed | Earlier preferred | Wordplay preferred | Tied |
| --- | ---: | ---: | ---: | ---: | ---: |
| Main prompts | 18/18 | 18/18 | 2 | 6 | 10 |
| Additional prompts | 6/6 | 6/6 | 1 | 1 | 4 |

Two sessions using the same model and writing preferences ran the same ordered batch. Each session used one version and retained context between prompts. Neither writer saw the pass conditions. A third AI session saw the prompts, criteria and responses with version names hidden. The presentation order was shuffled and balanced. The reviewer checked each response against its criterion before comparing clarity, voice and restraint.

A pass meant the response met that case’s requirements. Preference was a separate judgment. Ten main cases had identical draft text after stripping the change notes. Repeating the two clean edits left the wording unchanged in both versions.

The local checker caught 14 deliberately introduced changes in a separate test. Those checks concern text differences. The distinction between an observation and a diagnosis still requires judgment.

This was a single run with a single AI reviewer. The results do not measure authorship, detector performance or how often an individual reader would prefer an edit.
