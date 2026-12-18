"""Bætir .jpg/.png-myndunum úr myndir_Kolgrafafj (Transcend-diskur) í myndasafnið.

Minnkar í mest 2048 px, webp, án lýsigagna. Frumskrám er ekki breytt. Má keyra aftur: sleppir því sem er komið.
Hvaða frumskrá varð að hvaða mynd: skriftur/myndasafn_jpg.csv
Keyrsla:  python3 skriftur/myndasafn_jpg.py
"""
import csv, pathlib, re, subprocess
from multiprocessing.pool import ThreadPool

SRC = pathlib.Path("/run/media/valtyr/TRANSCEND/botndyr/myndir_Kolgrafafj")
REPO = pathlib.Path(__file__).resolve().parent.parent
SLEPPA_MOPPUM = {"ómerkt", "angi"}
SLEPPA_SKRAM = {"35460345.jpg"}  # skönnuð síða úr fræðiriti
# mappa á diski -> (slóð, titill); titill None = síðan er þegar til
KORT = {
    ".": ("nemertea", None), "Pectinariidae": ("pectinaria-granulata", None),
    "Óþekkt": ("othekkt", None), "Etone longa": ("eteone-longa", None),
    "amphipoda/Corophium bonnellii": ("corophium-bonnellii", None),
    "C.capitata": ("capitella-capitata", "Capitella capitata"),
    "Exogone verrugera": ("exogone-verugera", "Exogone verugera"),
    "Spaerosyllis": ("sphaerosyllis", "Sphaerosyllis"),
    "Ophryotrocha cf Cosmetandra": ("ophryotrocha-cf-cosmetandra", "Ophryotrocha cf. cosmetandra"),
    "Oligochaeta/Tubificoides_kozloffi": ("tubificoides-kozloffi", "Tubificoides kozloffi"),
    "slöngustjörnur": ("slongustjornur", "Slöngustjörnur"),
    "harpacticoida": ("harpacticoida", "Harpacticoida"), "pycnogonida": ("pycnogonida", "Pycnogonida"),
}

# mynd sem á að vera fremst (og þar með forsíðumynd) á nýjum síðum
FREMST = {'eunoe-nodosa': 'IMG_0038.JPG', 'harmothoe-imbricata': 'IMG_2685.JPG', 'brada-inhabilis': 'Brada inhabilis (4).JPG', 'slongustjornur': 'IMG_2197.JPG'}


def rod(p):
    """Náttúruleg röð: 'X.JPG' á undan 'X (2).JPG' á undan 'X (10).JPG'."""
    return [int(x) if x.isdigit() else x.lower() for x in re.split(r"(\d+)", p.stem)]


moppur = {}
for p in SRC.rglob("*"):
    if p.suffix.lower() not in (".jpg", ".png") or ".Metadata" in p.parts or p.name in SLEPPA_SKRAM:
        continue
    m = str(p.parent.relative_to(SRC))
    if m not in SLEPPA_MOPPUM:
        moppur.setdefault(m, []).append(p)

verk, nyjar = [], {}
n = {}
for m in sorted(moppur):
    nafn = m.split("/")[-1]
    slod, titill = KORT.get(m, (nafn.lower().replace(" ", "-"), nafn))
    if not (REPO / f"content/myndasafn/{slod}.md").exists():
        assert titill, m
        nyjar[slod] = titill
    for p in sorted(moppur[m], key=lambda p: (p.name != FREMST.get(slod), rod(p))):
        n[slod] = n.get(slod, 0) + 1
        verk.append((p, REPO / f"static/myndir/{slod}/mynd-{n[slod]:02d}.webp"))


def breyta(v):
    inn, ut = v
    if not ut.exists():
        ut.parent.mkdir(parents=True, exist_ok=True)
        subprocess.run(["magick", str(inn), "-auto-orient", "-resize", "2048x2048>", "-strip", "-quality", "85",
                        str(ut)], check=True)


with ThreadPool(5) as pool:
    for i, _ in enumerate(pool.imap_unordered(breyta, verk), 1):
        if i % 50 == 0:
            print(i, flush=True)

with open(REPO / "skriftur/myndasafn_jpg.csv", "w", newline="") as f:
    csv.writer(f).writerows([("frumskra", "mynd")] + [(i.relative_to(SRC), u.relative_to(REPO)) for i, u in verk])

for slod in n:
    md = REPO / f"content/myndasafn/{slod}.md"
    fjoldi = len(list((REPO / f"static/myndir/{slod}").glob("*.webp")))
    if slod in nyjar:
        t = nyjar[slod]
        md.write_text(f'---\ntitle: "{t}"\ndate: 2026-12-16\ndraft: false\nmyndafjoldi: {fjoldi}\n---\n\n'
                      f'{{{{< load-photoswipe >}}}}\n\n{{{{< gallery dir="myndir/{slod}" caption-text="{t}" >}}}}{{{{< /gallery >}}}}\n')
    else:
        md.write_text(re.sub(r"(?m)^myndafjoldi: \d+", f"myndafjoldi: {fjoldi}", md.read_text()))
print(len(verk), "myndir,", len(nyjar), "nýjar síður:", ", ".join(nyjar))
