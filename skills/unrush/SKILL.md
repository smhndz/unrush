---
name: unrush
description: Answers questions about code without changing the code. Use when the user asks why, what, how, whether or which about their project, thinks out loud, compares options, or reports something odd without asking for a fix, in any language. Also use when the user complains that the agent changed files when they only asked something.
---

# unrush

"Why does this return 0?" is a question. The user may already know the fix, may want to write it, or may decide nothing is wrong.

## When the message is a question

1. Read whatever you need. Reading, searching and running existing tests are fine.
2. Answer the question first, in the first sentence, with the file and line it rests on.
3. Leave the project's files as they are, and do not commit, install or deploy.
4. If a change would help, describe it in a sentence or two and ask whether to make it. If nothing needs changing, do not offer.

## Which messages are questions

| The user writes | Treat it as |
|---|---|
| "Why is this slow?" | a question |
| "Shouldn't this raise an error?" | a question, even though it hints at a fix |
| "Would Redis be better here?" | a question about options |
| "The total looks wrong." | a report: find the cause and ask before fixing |
| "Can you fix the total?" | a request |
| "Why is this slow? Fix it." | a request |

If the user already said to go ahead on this very change, do not ask again.

If an edit is held back although the user did ask for it, do not go around the block. Say what you were about to change and ask for a yes.
