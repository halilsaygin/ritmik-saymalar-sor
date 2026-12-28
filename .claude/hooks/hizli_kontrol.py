import json, os, subprocess, sys

def _dene(komut, d, sinir=240):
    """Komutu proje dizininde (Windows tarafında) çalıştırır; başarılıysa True."""
    import subprocess
    PS = "/mnt/c/Windows/System32/WindowsPowerShell/v1.0/powershell.exe"
    try:
        if os.name == "nt":
            r = subprocess.run(komut, shell=True, cwd=d, capture_output=True, text=True,
                               timeout=sinir, errors="replace")
        else:
            r = subprocess.run([PS, "-NoProfile", "-Command",
                                "$env:PYTHONPATH='.;src'; " + komut],
                               cwd=d, capture_output=True, timeout=sinir)
        return r.returncode == 0
    except Exception:
        return False


def test_bul(d, stack, adaylar):
    """Adayları sırayla dener, geçeni döndürür; hiçbiri geçmezse derleme kontrolü."""
    if not adaylar:
        return "", ""
    for k in adaylar:
        if _dene(k, d):
            return k, ""
    if stack == "python":
        return "python -m compileall -q .", "testler çalışmadı, derleme kontrolü kullanılıyor"
    if stack == "node":
        return 'node --check server.js', "testler çalışmadı, sözdizimi kontrolü kullanılıyor"
    return "", ""



def main():
    try:
        data = json.load(sys.stdin)
    except Exception:
        return 0
    fp = ((data.get("tool_input") or {}).get("file_path") or "").strip()
    if not fp or not os.path.exists(fp):
        return 0
    norm = fp.replace("\\", "/")
    if any(x in norm for x in ("/temp/", "/.venv/", "/node_modules/", "/graphify-out/", "/.claude/")):
        return 0
    ext = os.path.splitext(fp)[1].lower()
    if ext == ".py":
        r = subprocess.run([sys.executable, "-m", "py_compile", fp], capture_output=True, text=True)
    elif ext in (".js", ".mjs"):
        r = subprocess.run(["node", "--check", fp], capture_output=True, text=True)
    elif ext == ".json":
        try:
            json.load(open(fp, encoding="utf-8"))
            return 0
        except Exception as e:
            print("%s: JSON hatası: %s" % (os.path.basename(fp), e), file=sys.stderr)
            return 2
    else:
        return 0
    if r.returncode != 0:
        print("%s derlenemedi:\n%s" % (os.path.basename(fp), (r.stderr or r.stdout)[-800:]), file=sys.stderr)
        return 2
    return 0

sys.exit(main())
