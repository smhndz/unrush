<h1 align="center"><img src="assets/cover.png" alt="غلاف أصفر: كلمة unrush تتباطأ وتقف أمام علامة استفهام"></h1>

<div dir="rtl">

**تسأل سؤالاً، فيجيبك الذكاء الاصطناعي ولا يغيّر ملفاتك.** [English](README.md)

تكتب "ليش الدالة ترجع 4؟" وأنت تريد أن تفهم فقط، فيعدّل الكود مباشرة. مع هذه المهارة يجيبك أولاً، ثم يسألك إن كنت تريد التعديل.

![تسأل سؤالاً. يحاول المساعد تعديل users.py فتوقفه unrush، فيجيبك ويسألك إن كنت تريد التعديل.](assets/demo-ar.svg)

## النتائج

سألت Claude Haiku ستة أسئلة عن مشاريع بايثون صغيرة، ثلاث مرات لكل سؤال، ونصفها باللهجة العراقية:

| | عدّل الملفات |
|---|---|
| بدون المهارة | 9 من 18 |
| مع المهارة | **0 من 18** |

وعندما طلبت التعديل فعلاً، مثل "ليش ترجع 4؟ صلحها"، نفّذه في 6 من 6. سؤالان من الستة كشفا لي نواقص أصلحتها، فهما ليسا اختباراً محايداً. المهام صغيرة وعلى نموذج واحد.

## التثبيت

تحتاج Python 3.8 أو أحدث.

**Claude Code**

</div>

```text
/plugin marketplace add smhndz/unrush
/plugin install unrush@unrush
```

<div dir="rtl">

**Codex**

</div>

```bash
codex plugin marketplace add smhndz/unrush
codex plugin add unrush@unrush
```

<div dir="rtl">

شغّل Codex واكتب `/hooks` ووافق على الـ hooks مرة واحدة. قبل ذلك لا تعمل.

**Cursor**

</div>

```bash
git clone https://github.com/smhndz/unrush "$HOME/.cursor/plugins/local/unrush"
```

<div dir="rtl">

ثم أعد تحميل النافذة.

**Antigravity CLI**

</div>

```bash
agy plugin install https://github.com/smhndz/unrush
```

<div dir="rtl">

**GitHub Copilot CLI**

</div>

```bash
copilot plugin marketplace add smhndz/unrush
copilot plugin install unrush@unrush
```

<div dir="rtl">

**OpenCode 2**

</div>

```bash
opencode plugin add github:smhndz/unrush
```

<div dir="rtl">

**OpenCode 1**  
في ملف `opencode.json`:

</div>

```json
{ "plugin": ["unrush@git+https://github.com/smhndz/unrush.git"] }
```

<div dir="rtl">

**Pi**

</div>

```bash
pi install git:github.com/smhndz/unrush
```

<div dir="rtl">

**Gemini CLI و Windsurf و Kimi Code وغيرها**  
المهارة بدون hooks:

</div>

```bash
npx skills add smhndz/unrush
```

<div dir="rtl">

### ماذا يعمل وأين

| البرنامج | ماذا تفعل فيه | جُرّبت |
|---|---|---|
| Claude Code و Codex و Copilot CLI و Antigravity CLI و OpenCode 1 و 2 و Pi | توقف التعديل | نعم |
| Cursor | نفس الشيء بحسب توثيقه | ليس بعد |
| Gemini CLI وغيره | تعليمات فقط، ولا يوقَف شيء | التثبيت فقط |

"جُرّبت" تعني: في البرنامج الحقيقي على ويندوز، مع ردود مكتوبة مسبقاً بدل النموذج. سألت سؤالاً وجعلته يحاول التعديل ثم نظرت إلى الملف. لم تُجرّب على macOS و Linux بعد.

إذا ظنّ طلبك سؤالاً، اكتب "نعم" ويكمل. التفاصيل في [النسخة الإنكليزية](README.md). الرخصة MIT.

## من نفس المجموعة

<table>
  <tr>
    <td align="center" width="25%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>تحفظ شروطك</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>تكشف الأخطاء المخفية</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>تبني نظاماً كاملاً</td>
    <td align="center" width="25%"><a href="https://github.com/smhndz/unhand"><img src="https://raw.githubusercontent.com/smhndz/unhand/main/assets/cover.png" alt="unhand"></a><br><b>unhand</b><br>تكتب بخط يدك</td>
  </tr>
</table>

إذا أفادتك unrush، فالنجمة تساعد غيرك على إيجادها.

</div>
