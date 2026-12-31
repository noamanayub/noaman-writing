# AI writing and plagiarism

## Which skill for which job

| Job | Use |
|---|---|
| Make research writing sound human and keep every fact | `/noaman-humanize`. **Start here.** |
| Find and fix copied wording | `/noaman-plagiarism`. **Start here.** |
| A second edit of a letter, email or web text | `/humanizer` |
| A score and a list of AI-sounding phrases, without internet | `/zero-slop` |
| Only a list of problems, no changes | `/no-ai-slop` |
| Hidden characters from copy and paste | `clean-user-facing-text`, already in your Claude |

`/noaman-humanize` joins the best parts of the others:

| Skill | Best at | What we took |
|---|---|---|
| [humanizer](https://github.com/blader/humanizer) | Editing without changing the meaning | Its rules on what must not change |
| [ZeroSlop](https://github.com/manavmishra/ZeroSlop) | Measuring | Its offline score, and its check that no number or citation was lost |
| [no-ai-slop](https://github.com/petergyang/no-ai-slop) | Pointing out problems | "Check only" mode, and the question "could this sentence sit in any paper?" |
| [AIGC Detector & Rewriter](https://github.com/Moonlit-Pages/AIGC-Detector-Rewriter-Skill) | Careful thesis edits | Edit as little as possible. Never regenerate a whole chapter, never translate back and forth. Not installed. |

## Wikipedia's rules

`WIKIPEDIA-AI-RULES.md` turns Wikipedia's page [Signs of AI writing](https://en.wikipedia.org/wiki/Wikipedia:Signs_of_AI_writing) into one instruction of under 1,500 characters. The installer makes it permanent, so Claude follows it in every chat.

Two things to know:
- The page now says that a text with no dashes at all is also a sign of AI. So the rule asks for few dashes and varied punctuation. It does not ban them.
- The page says the real problem is missing facts and weak sources. Changing words alone does not fix that.

## Turnitin and iThenticate

No free tool can copy these. They compare your paper with a huge private collection. `/noaman-plagiarism` compares it with the source files you give it.

1. Ask your university or supervisor for access. Many journals use iThenticate through [Crossref Similarity Check](https://www.crossref.org/services/similarity-check/).
2. For a draft, ask for the setting **no repository**. If the draft is stored, your final paper can match your own draft, up to 100% ([Oxford Brookes University](https://telsupport.brookes.ac.uk/articles/why-are-submissions-showing-100-similarity-scores-in-a-coursework-dropbox/)).
3. Leave out quotations and the reference list before you read the number.
4. Look at the largest single match and where it is. Many small matches in the methods are normal. One copied paragraph in the discussion is serious.
5. No percentage is right for all journals. Ask yours.
6. The AI score is separate from the similarity score. Below 20%, Turnitin shows `*%` and no number, because false alarms are more common there ([Turnitin](https://helpcenter.turnitin.com/hc/en-us/articles/46245332050317-Why-is-the-AI-Writing-Detection-report-score-showing-as)).

## Tools we left out, and why

| Tool | Why |
|---|---|
| [turnitin0_skill](https://github.com/pengchenghaoche51/turnitin0_skill) | Its own page says it has no link to Turnitin. It wants a Google login and PayPal, and uploads your whole paper to its server. An unpublished paper could leak, or be stored and later match your own submission. |
| Any "bypass Turnitin", "undetectable" or "0% AI" tool | They swap words and can change your meaning. Hiding AI use from a journal breaks its rules and can get a paper retracted. |
| Skills that print a "Turnitin score" without Turnitin | The number is a guess |
| `remove-ai-marks` on figures | Fine for your own web images. Do not use it to hide that a figure in a paper was made by AI. |

## Rules

1. **Say that you used AI.** Journals allow help with writing when you state the tool and what it did. Clean writing does not replace that sentence.
2. **Never promise or chase a detector score.** Detectors make mistakes, and they often flag people who write English as a second language ([Liang and others, 2023](https://doi.org/10.1016/j.patter.2023.100779)). If you are wrongly flagged, show your drafts and version history.
3. **Fix the facts first,** then the words.
4. **Copied text is fixed by citing, quoting or writing it fresh from your own understanding.** Swapping synonyms is still plagiarism.
5. **Your own old text counts too.** Cite it and rewrite it.
6. **Never paste an unpublished paper or patient data into an online checker** that your university did not provide.
