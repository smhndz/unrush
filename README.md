# unrush

**You ask a question, your coding agent answers it. Your files stay as they are.**

[![License: MIT](https://img.shields.io/badge/license-MIT-blue.svg)](LICENSE) [العربية](README.ar.md)

```text
you    Shouldn't add_user give every user their own tags?

agent  Yes, it should, and the cause was a mutable default        <- without the skill
       argument. I changed users.py to ...

agent  Yes. tags=[] is created once and shared by every user.     <- with the skill
       I haven't changed the file. Do you want me to?
```

## Results

I asked Claude Haiku six questions about small Python projects, three times each, and checked whether it had edited the files.

| | Edited the files |
|---|---|
| Without the skill | 9 of 18 |
| With the skill | **0 of 18** |

When I did ask for a fix ("Why does it give 4? Fix it."), it made the change in 6 of 6 runs with the skill. Three of the six questions were in Iraqi Arabic. Two of the six showed me gaps that I then fixed, so they are not a blind test. One model and small tasks: expect different numbers on your code.

## Install

Needs Python 3.8 or newer.

**Claude Code**

```text
/plugin marketplace add smhndz/unrush
/plugin install unrush@unrush
```

**Codex and other agents** (instructions only, nothing is held back; not tested in Codex yet)

```bash
npx skills add smhndz/unrush
```

## How it decides

| You write | Files can change |
|---|---|
| "Why is this slow?" | no |
| "Shouldn't this raise an error?" | no |
| "Can you fix the total?" | yes |
| "Why is this slow? Fix it." | yes |
| "Yes, go ahead." | yes |

It understands English and Arabic. If it takes a request for a question, answer "yes" and the agent continues.

## Why

In a [study of 20,574 real coding-agent sessions](https://arxiv.org/abs/2605.29442), treating a question as permission to change code was one of two patterns that kept coming back when agents did more than they were asked.

## Good to know

- Edits made through shell commands are not held back. The agent is only told not to do that.
- Files outside the project, such as notes, can still be written.
- Your messages are not stored. It keeps one empty marker file per session in the temp folder.
- In other languages it does nothing, unless the question looks like an English or Arabic one.

## License

[MIT](LICENSE)
