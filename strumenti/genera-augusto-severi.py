r"""Fa la lezione augusto-severi.html COPIANDO lo schema del vault (non lo riscrive).
Fonte: wiki\Storia\schemi\Schema verifica - Da Augusto ai Severi e il cristianesimo.html
(slide Lunari, Le vie della civilta' vol.2, lezioni 2-3-4; fatto da Elettra il 07/12/2026).
Ogni riquadro dello schema diventa un riquadro della lezione col tasto Ascolta.
Le parole tutte maiuscole vengono scritte normali e rese maiuscole dal CSS,
cosi' la voce le legge come parole e non lettera per lettera.
Uso:  py strumenti\genera-augusto-severi.py   poi   py strumenti\genera-audio.py
"""
import re
from pathlib import Path
from bs4 import BeautifulSoup

R = Path(__file__).resolve().parent.parent
FONTE = Path(r"C:\Users\PC\OneDrive\Desktop\obsidian\la mente di irene per lo studio\wiki\Storia\schemi"
             r"\Schema verifica - Da Augusto ai Severi e il cristianesimo.html")
ANCORE = ["augusto", "impero", "cristianesimo"]
COLORI = {"c1": "#8E3B46", "c2": "#0369A1", "c3": "#7E22CE", "c4": "#15803D", "c5": "#B45309", "c6": "#0F766E"}
GIORNI = ["Giorno 1 · lunedì 7", "Giorno 2 · martedì 8", "Giorno 3 · mercoledì 9"]


def normale(s):
    # AZIO -> Azio, D'IMPERO -> D'impero; lascia stare a.C., d.C., numeri
    return re.sub(r"\b([A-ZÀ-Ý][A-ZÀ-Ý']+)\b", lambda m: m.group(1).capitalize(), s)


soup = BeautifulSoup(FONTE.read_text(encoding="utf-8"), "html.parser")
blocchi = []
for i, pag in enumerate(soup.select(".pagina")):
    titolo = pag.h1.get_text(" ", strip=True).replace(" · parole chiave", "")
    blocchi.append(f'  <h2 class="lezione" id="{ANCORE[i]}">{titolo}</h2>\n'
                   f'  <p class="sub">{GIORNI[i]} dicembre</p>')
    for box in pag.select(".box"):
        colore = [c for c in box["class"] if re.fullmatch(r"c\d", c)][0]
        righe = []
        for p in box.select("p"):
            b = p.b.get_text(" ", strip=True)
            p.b.decompose()
            resto = p.get_text(" ", strip=True)
            righe.append(f'      <li><span class="t">{normale(b)}</span> {normale(resto)}</li>')
        h2 = box.h2.get_text(" ", strip=True)
        blocchi.append(f'  <div class="card" style="--c:{COLORI[colore]}">\n    <h2>{h2}</h2>\n    <ul class="chiavi">\n'
                       + "\n".join(righe) + "\n    </ul>\n  </div>")

pagina = f"""<!DOCTYPE html>
<html lang="it">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>Storia - Da Augusto ai Severi e il cristianesimo</title>
<link rel="manifest" href="manifest.json">
<script src="alert.js"></script>
<meta name="theme-color" content="#FAF6EE">
<meta name="apple-mobile-web-app-capable" content="yes">
<meta name="apple-mobile-web-app-title" content="Storia di Irene">
<link rel="apple-touch-icon" href="icon-180.png">
<link rel="preconnect" href="https://fonts.googleapis.com">
<link rel="preconnect" href="https://fonts.gstatic.com" crossorigin>
<link href="https://fonts.googleapis.com/css2?family=Lexend:wght@400;500;600;700&display=swap" rel="stylesheet">
<link rel="stylesheet" href="style.css">
<style>
  /* generata da strumenti/genera-augusto-severi.py: non modificare a mano */
  h2.lezione{{text-align:center;color:var(--accent);margin:34px 0 2px;font-size:1.4rem;}}
  ul.chiavi{{list-style:none;padding:0;margin:0;}}
  ul.chiavi li{{padding:6px 0;border-top:1px dotted #d6d3d1;}}
  ul.chiavi li:first-child{{border-top:none;}}
  .t{{text-transform:uppercase;font-weight:bold;color:var(--c);}}
  .card[style]{{border-left:6px solid var(--c);}}
  .card[style] h2{{color:var(--c);}}
</style>
</head>
<body>
<div class="wrap">
  <a class="backbtn" href="piano-storia.html">← Il piano</a>
  <h1>🏛️ Da Augusto ai Severi e il cristianesimo</h1>
  <p class="sub">Le parole chiave dello schema · tre lezioni, una al giorno</p>

  <div class="card" data-no-voce>
    <p>📄 Lo stesso schema su carta: <a href="schemi/schema-augusto-severi.pdf">schema (3 pagine)</a> ·
    <a href="schemi/mappa-augusto-severi.pdf">mappa (1 pagina)</a></p>
    <div class="tip">🔊 Premi <b>Ascolta</b> su ogni riquadro, poi chiudi gli occhi e ripeti a voce le parole in colore.</div>
  </div>

{chr(10).join(blocchi)}

  <footer>🔗 <a href="piano-storia.html">Il piano</a> · <a href="index.html">Indice</a> · Fatto con cura per Irene 🌿</footer>
</div>
<script src="app.js"></script>
<script>if ('serviceWorker' in navigator) {{ navigator.serviceWorker.register('./service-worker.js'); }}</script>
</body>
</html>
"""
(R / "augusto-severi.html").write_text(pagina, encoding="utf-8")
print("scritta augusto-severi.html,", sum(1 for b in blocchi if 'class="card' in b), "riquadri")
