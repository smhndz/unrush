<h1 align="center"><img src="assets/cover.png" alt="غلاف أصفر: كلمة unrush تتباطأ وتقف أمام علامة استفهام"></h1>

<div dir="rtl">

**تسأل سؤالاً، فيجيبك الذكاء الاصطناعي ولا يغيّر ملفاتك.** [English](README.md)

تكتب "ليش الدالة ترجع 4؟" وأنت تريد أن تفهم فقط، فيعدّل الكود مباشرة. مع هذه المهارة يجيبك أولاً، ثم يسألك إن كنت تريد التعديل.

## النتائج

سألت Claude Haiku ستة أسئلة عن مشاريع بايثون صغيرة، ثلاث مرات لكل سؤال، ونصفها باللهجة العراقية:

| | عدّل الملفات |
|---|---|
| بدون المهارة | 9 من 18 |
| مع المهارة | **0 من 18** |

وعندما طلبت التعديل فعلاً، مثل "ليش ترجع 4؟ صلحها"، نفّذه في 6 من 6. سؤالان من الستة كشفا لي نواقص أصلحتها، فهما ليسا اختباراً محايداً. المهام صغيرة وعلى نموذج واحد.

## التثبيت

تحتاج Python 3.8 أو أحدث. في Claude Code:

</div>

```text
/plugin marketplace add smhndz/unrush
/plugin install unrush@unrush
```

<div dir="rtl">

في Codex وغيره (تعليمات فقط بدون منع، ولم أجربها هناك بعد):

</div>

```bash
npx skills add smhndz/unrush
```

<div dir="rtl">

إذا ظنّ طلبك سؤالاً، اكتب "نعم" ويكمل. التفاصيل في [النسخة الإنكليزية](README.md). الرخصة MIT.

## من نفس المجموعة

<table>
  <tr>
    <td align="center" width="33%"><a href="https://github.com/smhndz/untouch"><img src="https://raw.githubusercontent.com/smhndz/untouch/main/assets/cover.png" alt="untouch"></a><br><b>untouch</b><br>تحفظ شروطك</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/unhide"><img src="https://raw.githubusercontent.com/smhndz/unhide/main/assets/cover.png" alt="unhide"></a><br><b>unhide</b><br>تكشف الأخطاء المخفية</td>
    <td align="center" width="33%"><a href="https://github.com/smhndz/topout"><img src="https://raw.githubusercontent.com/smhndz/topout/main/assets/cover.png" alt="topout"></a><br><b>topout</b><br>تبني نظاماً كاملاً</td>
  </tr>
</table>

</div>
