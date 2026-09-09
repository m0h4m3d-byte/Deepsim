# NOTES — DeepSim Kaggriculture (الجذر)

> هذا الملف يحل محل `PROJECT_NOTES.md` المحذوف (توثيق قديم غير معتمد).
> المصدر الوحيد للأرقام: `brain_only/config.py` و `src/config.py` منفصلان.

## الحالة الحالية (brain_only)
- `main.py:21` `USE_BRAIN_ONLY=True` — النموذج المستقل `brain_only/*`
- `AVG32 vs pass حتمي = 98,714` (`seed-in-make` 0-31) بعد عزل `أ-د`
- الساعة `brain_only/tile_clock.py` + البوصلة `brain_only/compass.py` + السوق `brain_only/market_model.py` + الملاحة `brain_only/tileclock_engine.py` = العقل الجماعي، `brain_only/planner.py` هو المنسق

## ملفات التوثيق
- جذر: `NOTES.md` (هذا الملف) — نظرة عامة
- تجريبي: `brain_only/NOTES.md` — تفاصيل `brain_only` فقط
