#!/bin/bash
# Types CONARH invite note into focused empty field (DISPLAY=:4).
# Usage: type_nota_conarh.sh <PrimeiroNome>
set -euo pipefail
NOME="${1:?primeiro nome}"
export DISPLAY=:4
sleep 0.4

python3 - "$NOME" <<'PY'
import sys, subprocess, time, os, tempfile
os.environ["DISPLAY"] = ":4"
nome = sys.argv[1]

KEYMAP = {
  "á":"aacute","à":"agrave","â":"acircumflex","ã":"atilde",
  "é":"eacute","ê":"ecircumflex","í":"iacute",
  "ó":"oacute","ô":"ocircumflex","õ":"otilde",
  "ú":"uacute","ç":"ccedilla",
  "Á":"Aacute","É":"Eacute","Í":"Iacute","Ó":"Oacute","Ú":"Uacute","Ç":"Ccedilla",
  "Ê":"Ecircumflex","Ô":"Ocircumflex","Ã":"Atilde",
}

nota = (
  f"Oi, {nome}, tudo bem? Aqui é o Antônio, do Grupo T&M. "
  f"Você passou pelo nosso stand no CONARH e fiquei com vontade de manter contato. "
  f"Posto por aqui sobre RH, uniformes e kits, e vai ser bom ter você por perto. Um abraço!"
)

def run(cmd):
    subprocess.check_call(cmd)

def type_ascii(s):
    if not s:
        return
    for i in range(0, len(s), 24):
        chunk = s[i:i+24]
        run(["xdotool", "type", "--delay", "400", "--clearmodifiers", "--", chunk])
        time.sleep(0.3)

def type_accent(ch):
    # 1) UTF-8 via --file (more reliable for some sessions)
    path = None
    try:
        with tempfile.NamedTemporaryFile("w", encoding="utf-8", delete=False) as f:
            f.write(ch)
            path = f.name
        run(["xdotool", "type", "--delay", "250", "--clearmodifiers", "--file", path])
        time.sleep(0.45)
    finally:
        if path:
            try: os.unlink(path)
            except OSError: pass
    # 2) Also fire keysym once as reinforcement only if file method is flaky —
    # DO NOT double-fire: skip keysym here; agent verifies and retries whole note if needed.

def type_accent_keysym_only(ch):
    ks = KEYMAP[ch]
    for _ in range(3):
        run(["xdotool", "key", "--delay", "300", "--clearmodifiers", ks])
        time.sleep(0.4)
        break

# Prefer keysym first (worked for Natália), then file fallback if env var set
method = os.environ.get("NOTA_ACCENT_METHOD", "file")  # keysym|file

buf = []
def flush():
    global buf
    if buf:
        type_ascii("".join(buf))
        buf = []

for ch in nota:
    if ch in KEYMAP:
        flush()
        if method == "file":
            type_accent(ch)
        else:
            type_accent_keysym_only(ch)
    else:
        buf.append(ch)
flush()

print(f"TYPED_OK method={method} nome={nome} expected_len={len(nota)}")
print("EXPECTED_TEXT_BEGIN:" + nota[:60])
print("EXPECTED_TEXT_END:" + nota[-40:])
print("EXPECTED_FULL:" + nota)
PY
