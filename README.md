<h1 align="center"><img src="assets/cover.png" alt="Yellow cover: the word unrush brakes and stops in front of a question mark"></h1>

<p align="center"><b>You ask a question, your coding agent answers it. Your files stay as they are.</b></p>

<p align="center">
  <a href="#install"><img src="https://img.shields.io/badge/works_in-Claude_Code_%7C_Codex_%7C_Antigravity_%7C_Copilot_%7C_OpenCode_%7C_Pi-d97757" alt="Works in Claude Code, Codex, Antigravity, Copilot, OpenCode and Pi"></a>
  <a href="LICENSE"><img src="https://img.shields.io/badge/license-MIT-2f6feb" alt="License: MIT"></a>
</p>

<p align="center"><a href="#results">Results</a> · <a href="#install">Install</a> · <a href="#how-it-decides">How it decides</a> · <a href="README.ar.md">العربية</a></p>

![You ask a question. The agent tries to edit users.py and is held back. It answers and asks if you want the change.](assets/demo-en.svg)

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

**Codex**

```bash
codex plugin marketplace add smhndz/unrush
codex plugin add unrush@unrush
```

Start Codex, type `/hooks` and trust the hooks once. Until then they do not run.

**Cursor**

```bash
git clone https://github.com/smhndz/unrush "$HOME/.cursor/plugins/local/unrush"
```

Then reload the window.

**Antigravity CLI**

```bash
agy plugin install https://github.com/smhndz/unrush
```

**GitHub Copilot CLI**

```bash
copilot plugin marketplace add smhndz/unrush
copilot plugin install unrush@unrush
```

**OpenCode 2**

```bash
opencode plugin add github:smhndz/unrush
```

**OpenCode 1**  
In `opencode.json`:

```json
{ "plugin": ["unrush@git+https://github.com/smhndz/unrush.git"] }
```

**Pi**

```bash
pi install git:github.com/smhndz/unrush
```

**Gemini CLI, Windsurf, Kimi Code and others**  
The skill without the hooks:

```bash
npx skills add smhndz/unrush
```

### What works where

| Agent | What it does there | Tried |
|---|---|---|
| Claude Code, Codex, Copilot CLI, Antigravity CLI, OpenCode 1 and 2, Pi | Holds edits back | yes |
| Cursor | The same, going by its documentation | not yet |
| Gemini CLI and others | Instructions only. Nothing is held back. | only that it installs |

"Tried" means: in the real program, on Windows, with scripted replies in place of a model. I asked a question, had it try to edit, and looked at the file afterwards. macOS and Linux are not tried yet. If it does not work for you, please [open an issue](https://github.com/smhndz/unrush/issues).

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
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>Keeps the limits you state</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>Stops hidden errors</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>Builds a whole system</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>Writes in your handwriting</td>
  </tr>
</table>

If unrush saved you some trouble, a star helps other people find it.

## License

[MIT](LICENSE)
