"""Turn this OpenUltron copy into JARVIS: wake word, orb label and female voice. Run once."""
import re
from pathlib import Path

ROOT = Path(__file__).parent
DESKTOP = "src/ultron/ultron_desktop.py"
JARVIS = r"(jarvis|jarvi|jervis|jarves|jarvas|jar vis|travis)"


def edit(path, pattern, new):
    f = ROOT / path
    text = f.read_text(encoding="utf-8")
    out, n = re.subn(pattern, lambda m: new, text, count=1, flags=re.M)
    if n:
        f.write_bytes(out.encode("utf-8"))
    print("changed" if n else "not found (already done?)", path, "->", new[:40])


edit(DESKTOP, r"^_ULTRON = r.*$", f'_ULTRON = r"{JARVIS}"')
edit(DESKTOP, r'hotwords="Ultron"', 'hotwords="Jarvis"')
edit(DESKTOP, r'^_STT_HINTS = "Ultron,', '_STT_HINTS = "Jarvis,')
edit(DESKTOP, r'text="ULTRON", fill="#1a0202"', 'text="JARVIS", fill="#1a0202"')
edit(DESKTOP, r'text="ULTRON", fill="#ff3b2e"', 'text="JARVIS", fill="#ff3b2e"')
edit("src/ultron/server/pilot_mode.py", r"\(\?:ultron\)", "(?:jarvis)")

keys = Path.home() / ".openjarvis" / "cloud-keys.env"
keys.parent.mkdir(exist_ok=True)
old = keys.read_text(encoding="utf-8-sig") if keys.exists() else ""
want = {"ULTRON_VOICE": "en-US-AnaNeural", "ULTRON_PITCH": "+10Hz", "ULTRON_FX": "0"}
add = [f"{k}={v}" for k, v in want.items() if k + "=" not in old]
keys.write_text("\n".join([old.rstrip(), *add]).strip() + "\n", encoding="utf-8")
print("Voice settings saved in", keys)
