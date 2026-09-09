"""
compass.py — البوصلة + الملاح للوكيل
يجمع: الساعة (day) + ماسح السوق (prices/inventory) + الجغرافيا (SHED_TILES, spawn) + الميتا داتا (MARKET_META)
يعطي اتجاهاً واضحاً لكل عامل بدل WEST/EAST العشوائي
Shed at (4,4)/(5,4)/(4,5)/(5,5) — not a tile, workers spawn there NWSE
"""
from typing import Dict, List, Tuple
from brain_only.config import SHED_TILES, MARKET_META, CROP_CONFIG

# Spawn order as in main.py: farmer at (4,4), hands at (5,4),(4,5),(5,5) NWSE
SPAWN_TILES = [(4,4), (5,4), (4,5), (5,5)]

def compass_direction(day: int, market: Dict, tiles) -> Dict:
    """تحسب الاتجاه المفضل: crop/land/harvest بناءً على الوقت والسوق والجغرافيا
    ROI حتمي: yield × projected_price(harvest_day) − seed عبر MarketModel، لا سعر اللحظة
    """
    # 1) أفضل محصول حسب ROI المتوقع مع MarketModel projection
    best_crop = None
    best_roi = -1e9
    # حاول projection عبر MarketModel إذا توفر inventory
    proj_prices = {}
    try:
        inv = market.get("inventory", {}) if isinstance(market, dict) else {}
        shops = market.get("shops", []) if isinstance(market, dict) else []
        mday = market.get("day", day) if isinstance(market, dict) else day
        if inv:
            from brain_only.market_model import MarketModel, TownDemand
            td = TownDemand(shops, mday)
            mm = MarketModel(dict(inv), town=td)
            for c in ("WHEAT", "MELON", "STRAWBERRY", "CARROT"):
                cfg2 = CROP_CONFIG.get(c)
                if not cfg2: continue
                horizon = cfg2["first_yield_day"]
                # لا نعرض horizon سالب
                if day + horizon > 29: continue
                proj_prices[c] = mm.projected_price(c, horizon)
    except Exception:
        proj_prices = {}
    for crop in ("WHEAT", "MELON", "STRAWBERRY", "CARROT"):
        cfg = CROP_CONFIG.get(crop)
        if not cfg: continue
        if day + cfg["first_yield_day"] > 29: continue
        if crop == "MELON" and day > 13: continue
        if crop == "STRAWBERRY" and day > 22: continue
        price = proj_prices.get(crop)
        if price is None:
            meta = MARKET_META.get(crop, {})
            base = meta.get("base", 25)
            price = market.get("prices", {}).get(crop, base)
        # ROI حتمي: yield المتوقع × السعر المتوقع − تكلفة البذرة
        roi = cfg["max_yield"] * price - cfg["seed_cost"]
        if roi > best_roi:
            best_roi = roi
            best_crop = crop
    # 2) أفضل أرض: أقرب quadrant غير مفتوحة
    # 3) هل الحصاد أولوية؟
    return {"crop": best_crop, "roi": best_roi, "day": day}

def navigator_next_step(pos: Tuple[int,int], target: Tuple[int,int]) -> str:
    """ملاح: خطوة واحدة نحو الهدف مع تجنب LOCKED للعمل لكن مسموح المرور"""
    tx, ty = target
    fx, fy = pos
    if fx != tx:
        return "EAST" if tx > fx else "WEST"
    if fy != ty:
        return "SOUTH" if ty > fy else "NORTH"
    return "PASS"

def nearest_shed_tile(pos: Tuple[int,int]) -> Tuple[int,int]:
    return min(SHED_TILES, key=lambda s: abs(s[0]-pos[0]) + abs(s[1]-pos[1]))
