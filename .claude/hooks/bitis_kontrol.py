import json, os, subprocess, sys

KOK = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
PROJE = os.path.dirname(KOK)
try:
    cfg = json.load(open(os.path.join(KOK, "kontrol.json"), encoding="utf-8"))
except Exception:
    cfg = {}
test = (cfg.get("test") or "").strip()
if not test or os.environ.get("CLAUDE_ATLA_TEST"):
    sys.exit(0)
sinir = int(cfg.get("test_zaman_asimi", 180))
try:
    r = subprocess.run(test, shell=True, cwd=PROJE, capture_output=True, timeout=sinir)
except subprocess.TimeoutExpired:
    print("Test %s sn içinde bitmedi: %s" % (sinir, test), file=sys.stderr)
    sys.exit(2)
if r.returncode != 0:
    cikti = (r.stdout or b"").decode("utf-8", "replace") + (r.stderr or b"").decode("utf-8", "replace")
    print("Test düştü (%s). Son çıktı:\n%s" % (test, cikti[-1200:]), file=sys.stderr)
    sys.exit(2)
sys.exit(0)
