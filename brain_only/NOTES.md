# brain_only/NOTES — النموذج المستقل

> معزول بالكامل: جميع الواردات من `brain_only/*` فقط (`8/8 OK isolated`).
> لا يستورد من `src/*`.

## المكونات (العقل الجماعي)
- `tile_clock.py:1` — ساعة زمنية قراءة-فقط (7 توقيتات) تُستدعى طوال الوقت
- `compass.py:13` — بوصلة ROI حتمي `MarketModel.projected_price` + جغرافيا `SHED_TILES`
- `market_model.py:31` — ماسح سوق حتمي `price(inv)=base±amp·f(|inv-I0|)` + `TownDemand`
- `tileclock_engine.py:1` — محرك توجيه كامل `PRIORITY` + `decide_for_worker` يُستدعى طوال الوقت
- `planner.py:127` — منسق `collect_jobs` / `unit_action` (موزع، ليس عقلاً منفرداً)
- `economy.py:12` — محرك اقتصادي `MarketEngine` (أرقام من `brain_only/config.py`)

## القياسات الحالية
- `AVG32 vs pass = 98,714` بعد إصلاح أ (`عزل`) + ب (`مصدر واحد للمهام`) + ج (`توحيد ROI + حجز 4 خانات للبذور`) + د (`تعافي milk_crash`)
- `LAND_DAYS [5,8,12]` `WHEAT 127/MELON 14/STRAW 35` `config.py:15,194`

## الهدف
- `110k متوسط` — يتطلب تقليل تباين `seed26 42,987` وحركة مهدورة، ليس إصلاح تصادم إضافي
