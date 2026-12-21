# cron-explainer — understand any cron schedule in seconds, EN/AR

[![CI](https://github.com/DarkSoul-96/cron-explainer/actions/workflows/ci.yml/badge.svg)](https://github.com/DarkSoul-96/cron-explainer/actions/workflows/ci.yml)

**Paste a cron expression, get a plain-language explanation in English and Arabic — offline, no dependencies.**
**الصق تعبير cron وخد شرحه بلغة بسيطة بالإنجليزية والعربية — أوفلاين ومن غير أي مكتبات.**

## Try it | جرّبها

```bash
python3 cron_explainer.py "30 9 * * 1-5"
# at 09:30 on Monday, Tuesday, Wednesday, Thursday, Friday
# الساعة 09:30 يوم الاثنين, الثلاثاء, الأربعاء, الخميس, الجمعة

python3 cron_explainer.py "*/15 * * * *"
python3 cron_explainer.py "@daily"
```

Supports lists (`9,18`), ranges (`1-5`), steps (`*/15`), month/day names (`JAN`, `MON`), and aliases (`@daily`, `@weekly`, `@monthly`, `@hourly`, `@yearly`). Invalid expressions get a clear error instead of a wrong guess.

## Tests

```bash
python3 -m pytest tests/ -q
```

## Transparency | الشفافية

Built with AI assistance and published under Mohamed's (Dark Soul) supervision and review — not hand-written by him, and never claimed otherwise.
اتعملت بمساعدة الذكاء الاصطناعي واتنشرت تحت إشراف محمد (Dark Soul) ومراجعته — مش مكتوبة بإيده ومش بندّعي غير كده.

MIT License. ⭐ If it saved you a trip to a cron cheat-sheet, a star helps other learners find it.
