#!/usr/bin/env python3
"""switch.py — بدّل بين src و brain_only قبل الرفع"""
import pathlib
p = pathlib.Path("main.py")
t = p.read_text(encoding="utf-8")
import sys
mode = sys.argv[1] if len(sys.argv)>1 else ""
if mode in ("--brain","brain","1"):
    t = t.replace("USE_BRAIN_ONLY = False", "USE_BRAIN_ONLY = True")
    print("Switched to brain_only/planner.py")
elif mode in ("--src","src","0"):
    t = t.replace("USE_BRAIN_ONLY = True", "USE_BRAIN_ONLY = False")
    print("Switched to src/planner.py")
else:
    print("Usage: python switch.py --brain | --src")
    print(f"Current: {'brain_only' if 'USE_BRAIN_ONLY = True' in t else 'src'}")
    sys.exit(0)
p.write_text(t, encoding="utf-8")
print("Done. Check main.py line 7")
