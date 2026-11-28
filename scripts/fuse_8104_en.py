#!/usr/bin/env python3
"""Insertion des ajouts du 28 nov. 2026 dans le livre blanc ANGLAIS.

- 37 legendes de figures traduites (vague_9b_en.md) : inserees a la fin
  de la section de leur paire, avant son marqueur de fin (« — End of
  §8.x. — ») quand il existe, sinon avant le titre de la section
  suivante. Meme placement que la fusion FR.
- §8.104 traduite (vague_9a_en.md, SHA passe en argument) : inseree
  avant l'ancre « ### 8.5 Synthesis... », telle quelle.
- Ligne 110 au §7 (table Experiences), apres la ligne 109.
- Ligne de renvoi sans chiffre apres la table du §6.

Regles : aucune modification du texte des livrables ; verification des
SHA avant et apres ; sauvegarde `.bak-8104` avant ecriture.
Usage : fuse_8104_en.py <SHA-256 complet de vague_9a_en.md>
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
AMEL = RUNS / "ameliorations_20261128"
EN = AMEL / "livre-blanc-pdac-v6-en.md"
BACKUP = EN.with_suffix(".md.bak-8104")
CAPTIONS = AMEL / "traduction" / "vague_9b_en.md"
S104 = AMEL / "traduction" / "vague_9a_en.md"

EXP_EN = "70d24a6ae53a79ea2fc884d93654c7d19545402c2035345aa20f6fa9419e25b8"
EXP_CAP = "9eb90d91bce110f66e34403cc45d9bbda7acce916222545ba9afa7aafe407bfb"

PAIRS = ["8.4", "8.10", "8.13", "8.16", "8.23", "8.24", "8.30", "8.31",
         "8.69", "8.70", "8.71", "8.74", "8.79", "8.85", "8.88", "8.101", "8.102"]

ROW110_EN = ("| 110 | 28 Nov. 2026 | **Evidence matrix — the 17 pairs judged "
             "against the null (§8.104)** (table 17 rows × 7 columns: classic "
             "verdict (seed 42) 12/17, at 10 nulls 6 SOLID / 6 FRAGILE / "
             "5 NO, at 200 nulls 6 SOLID / 5 FRAGILE / 5 NO over 16 judged "
             "pairs (GSE313117 unconsolidated); direct tests and survival "
             "when measured; gaps named \"not measured\". Read-only "
             "compilation of the white book SHA 680e89a7…; pair figures "
             "inserted in their sections. Detail in §8.104. |")
REFERRAL_EN = ("Full evidence matrix for the 17 pairs (classic, 10- and "
               "200-null verdicts, direct tests, survival): see §8.104.")


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


if len(sys.argv) != 2:
    fail("usage : fuse_8104_en.py <SHA-256 complet de vague_9a_en.md>")
EXP_9A = sys.argv[1]

# --- 1. Verifications d'entree -------------------------------------------
en_text = EN.read_text(encoding="utf-8")
en_lines = en_text.split("\n")
print("livre blanc EN avant insertion:", len(en_lines), "lignes, SHA",
      sha256(EN)[:16])
if sha256(EN) != EXP_EN:
    fail("SHA du livre blanc EN != attendu 70d24a6a...")
if len(en_lines) != 27789 + 1:
    fail(f"lignes attendues 27790 (split), lues {len(en_lines)}")
if sha256(CAPTIONS) != EXP_CAP:
    fail("SHA vague_9b_en.md != attendu")
if sha256(S104) != EXP_9A:
    fail("SHA vague_9a_en.md != celui passe en argument")
print("SHAs d'entree OK : livre blanc EN, legendes 9b, §8.104 9a")

# --- 2. Blocs de legendes EN ----------------------------------------------
cap = CAPTIONS.read_text(encoding="utf-8")
sec_re = re.compile(r"^## .* — §8\.(\d+)\s*$")
fence_re = re.compile(r"^```markdown\s*$")
fig_blocks = {}
cur_sec = None
cur_title = None
lines = cap.split("\n")
i = 0
while i < len(lines):
    m = sec_re.match(lines[i])
    if m:
        cur_sec = "8." + m.group(1)
        fig_blocks.setdefault(cur_sec, [])
        i += 1
        continue
    if lines[i].startswith("### ") and cur_sec is not None:
        cur_title = lines[i]
        i += 1
        continue
    if fence_re.match(lines[i]):
        j = i + 1
        buf = []
        while j < len(lines) and lines[j] != "```":
            buf.append(lines[j])
            j += 1
        if j >= len(lines):
            fail("cloture de bloc manquante (9b)")
        imgs = [l for l in buf if l.startswith("![")]
        caps = [l for l in buf if l.startswith("**Figure —")]
        if len(imgs) != 1 or len(caps) != 1:
            fail(f"bloc {cur_sec} / {cur_title} : {len(imgs)} images, {len(caps)} legendes")
        fig_blocks[cur_sec].append((cur_title, buf))
        i = j + 1
        continue
    i += 1
if sorted(fig_blocks) != sorted(PAIRS):
    fail(f"sections 9b {sorted(fig_blocks)} != paires {sorted(PAIRS)}")
total = sum(len(v) for v in fig_blocks.values())
print("blocs legendes EN:", total, "sur", len(fig_blocks), "sections")
if total != 37:
    fail(f"blocs 9b : {total}, 37 attendus")

# --- 3. §8.104 EN ----------------------------------------------------------
s104_lines = S104.read_text(encoding="utf-8").split("\n")
if not s104_lines[0].startswith("### 8.104 Evidence matrix"):
    fail("§8.104 EN : premiere ligne inattendue : " + s104_lines[0][:80])
if not any(l == "— End of §8.104. —" for l in s104_lines):
    fail("§8.104 EN : marqueur de fin absent")
while s104_lines and s104_lines[-1] == "":
    s104_lines.pop()
print("§8.104 EN :", len(s104_lines), "lignes")

# --- 4. Ancres -------------------------------------------------------------
def find_unique(pat, what):
    hits = [k for k, l in enumerate(en_lines) if re.match(pat, l)]
    if len(hits) != 1:
        fail(f"{what} : {len(hits)} occurrences, 1 attendue")
    return hits[0]

def find_next_heading(start):
    for k in range(start + 1, len(en_lines)):
        if re.match(r"^### 8\.\d+ ", en_lines[k]):
            return k
    fail("titre de section suivante introuvable (EN)")

anchors = {}
for s in PAIRS:
    anchors[s] = find_unique(rf"^### {re.escape(s)} ", f"titre EN §{s}")
anchor_85 = find_unique(r"^### 8\.5 ", "ancre EN §8.5")
markers = {}
for s in PAIRS:
    hits = [k for k, l in enumerate(en_lines)
            if l == f"— End of §{s}. —"]
    if len(hits) == 1:
        markers[s] = hits[0]
    elif len(hits) > 1:
        fail(f"marqueur EN §{s} : {len(hits)} occurrences")
print("marqueurs EN trouves :", sorted(markers))

# --- 5. Insertions, de la fin vers le debut -------------------------------
ops = []
for s in PAIRS:
    blocks = []
    for title, buf in fig_blocks[s]:
        blocks.append(title)
        blocks.append("")
        blocks.extend(buf)
        blocks.append("")
    if s in markers:
        ops.append((markers[s], blocks))
    else:
        ops.append((find_next_heading(anchors[s]), blocks))
ops.append((anchor_85, s104_lines + ["", ""]))
ops.sort(key=lambda t: -t[0])
for idx, block in ops:
    en_lines[idx:idx] = block

# --- 6. Ligne 110 au §7 ----------------------------------------------------
idx109 = None
for k, l in enumerate(en_lines):
    if l.startswith("| 109 |"):
        idx109 = k
        break
if idx109 is None:
    fail("ligne 109 du §7 EN introuvable")
en_lines.insert(idx109 + 1, ROW110_EN)
print("ligne 110 du §7 EN ajoutee")

# --- 7. Renvoi apres la table du §6 ----------------------------------------
idx6 = None
for k, l in enumerate(en_lines):
    if l.startswith("| No remedy demonstrated by the pipeline |"):
        idx6 = k
        break
if idx6 is None:
    fail("derniere ligne de la table §6 EN introuvable")
en_lines.insert(idx6 + 1, REFERRAL_EN)
print("renvoi §8.104 EN ajoute apres la table du §6")

# --- 8. Verifications ------------------------------------------------------
text2 = "\n".join(en_lines)
n_doubled = len(re.findall(r"^### 8\.8\.", text2, flags=re.M))
n_img = len(re.findall(r"!\[.*\]\(figures/fig_[a-z0-9_.-]+\.png\)", text2))
n_mark104 = text2.count("— End of §8.104. —")
n_head104 = len(re.findall(r"^### 8\.104 ", text2, flags=re.M))
n_row110 = text2.count("| 110 | 28 Nov. 2026 |")
n_ref = text2.count("see §8.104.")
print("verifications EN : titres doubles =", n_doubled,
      "| images =", n_img, "| marqueur §8.104 =", n_mark104,
      "| titre §8.104 =", n_head104, "| ligne 110 =", n_row110,
      "| renvoi §6 =", n_ref)
if n_doubled != 0 or n_img != 37 or n_mark104 != 1 or n_head104 != 1:
    fail("verification post-insertion EN echouee (titres/images/§8.104)")
if n_row110 != 1 or n_ref != 1:
    fail("verification post-insertion EN echouee (§7/§6)")

BACKUP.write_text(en_text, encoding="utf-8")
EN.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc EN fusionne :", len(en_lines), "lignes, SHA",
      sha256(EN))
print("INSERTION EN TERMINEE")
