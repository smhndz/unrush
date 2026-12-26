<h1 align="center"><img src="assets/cover.png" alt="Yellow cover: the word unrush brakes and stops in front of a question mark"></h1>

<p align="center"><b>You ask a question, your coding agent answers it. Your files stay as they are.</b></p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/Claude_Code-plugin-d97757" alt="Claude Code plugin"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6feb" alt="License: MIT"></a>
</p>

<p align="center"><a href="#results">Results</a> · <a href="#install">Install</a> · <a href="#how-it-decides">How it decides</a> · <a href="README.ar.md">العربية</a></p>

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

## From the same set

<table>
  <tr>
    <td align="center" width="33%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>Keeps the limits you state</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>Stops hidden errors</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>Builds a whole system</td>
  </tr>
</table>

## License

[MIT](LICENSE)
