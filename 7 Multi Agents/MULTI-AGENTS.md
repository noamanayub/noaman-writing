# Multi agents

An agent is a separate Claude that works alone and then reports back. It has not seen your chat, so it is not influenced by what you hope to hear.

## Which skill starts which agents

| Command | Agents |
|---|---|
| `/noaman-gaps` | One finds gaps, then three check them at the same time |
| `/noaman-peer-review` | One reviews your paper |
| `/noaman-peer-review` with `panel` | Three reviewers with different seats |

## The five agents

| Agent | Its job |
|---|---|
| `noaman-gap-finder` | Finds up to 8 gaps. Each needs two real papers behind it. |
| `noaman-gap-check-done` | Tries to find the paper that already filled the gap |
| `noaman-gap-check-matters` | Asks who would use the answer |
| `noaman-gap-check-doable` | Asks whether you can finish it with your data and time |
| `noaman-peer-reviewer` | Reviews like a strict, fair journal reviewer. Seats: methods, field, critic. |

## How they decide

The three checkers do different jobs and cannot see each other. Three agents with the same question mostly agree with each other, and that proves nothing.

It is not a vote. One real paper that already did the study ends that gap, even if the other two checkers like it. An answer without evidence does not count.

## Rules

1. Agents read and report. They do not change your files.
2. Every claim needs a link or a DOI that the agent opened.
3. Review only your own papers. A paper you were asked to review for a journal is confidential.
4. After you fix a paper, use a new agent. The old one tends to agree with its own advice.
5. Stop after three rounds of review and say what is left.
6. Agents cost more of your Claude usage than a normal chat. Use the panel for papers that matter.

To change how an agent works, edit its file in `agents/` and run `install.ps1` again.
