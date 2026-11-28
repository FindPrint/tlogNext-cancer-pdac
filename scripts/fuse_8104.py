#!/usr/bin/env python3
"""Fusion des ameliorations du 28 nov. 2026 dans le livre blanc PDAC v6.

- 37 figures (chantier A) : inserees a la fin de la section de leur paire,
  avant son marqueur de fin quand il existe, sinon avant le titre de la
  section suivante. Texte et chemins repris tels quels de
  `insertion_figures.md` (blocs ```markdown, sans les clotures).
- §8.104 (chantier B) : `matrice_preuves.md` inseree avant l'ancre
  `### 8.5`, titre normalise, sous-titres renumerotes 8.104.1-6,
  note de fusion datee, marqueur de fin ajoute.
- Ligne 110 au §7 (table Experiences), apres la ligne 109.
- Ligne de renvoi sans chiffre apres la table du §6.

Regles : aucune modification du texte source des livrables (sauf la
normalisation du titre §8.104 et la renumerotation de ses sous-titres,
nommees ci-dessous) ; verification des SHA avant et apres ; sauvegarde
`.bak-8104` avant ecriture ; zero titre double, zero marqueur en double.
"""
import hashlib
import pathlib
import re
import sys

RUNS = pathlib.Path("/home/hatch/workspace/runs/pdac-v6")
AMEL = RUNS / "ameliorations_20261128"
GOAL = pathlib.Path("/home/hatch/workspace/goals/pdac-pseudo-time-validation-tlog28-cancer-project/files")
W = GOAL / "livre-blanc-pdac-v6.md"
BACKUP = W.with_suffix(".md.bak-8104")

EXPECTED = {
    "white": "680e89a70a0b3e4b395178a188664c0b91f3ebf2ffadb10f8366e96482c4e14b",
    "insertion": "54892b96f44a692b3cd48cee1776388fe96a4faff4da47ffe91d2efbd4f07b3a",
    "matrice": "43d1a49e32036a501eb1dae390ada824a6a58347a4bf58c7d8708ba893299c21",
    "manifeste": "3c8752cae8e63b094f39636be32c83a986bba1b2780397ef85090c88795df8f4",
}

PAIRS = ["8.4", "8.10", "8.13", "8.16", "8.23", "8.24", "8.30", "8.31",
         "8.69", "8.70", "8.71", "8.74", "8.79", "8.85", "8.88", "8.101", "8.102"]


def sha256(path):
    h = hashlib.sha256()
    with open(path, "rb") as f:
        for chunk in iter(lambda: f.read(1 << 20), b""):
            h.update(chunk)
    return h.hexdigest()


def fail(msg):
    print("ERREUR:", msg, file=sys.stderr)
    sys.exit(1)


# --- 1. Verifications d'entree -------------------------------------------
white = W.read_text(encoding="utf-8")
white_lines = white.split("\n")
print("livre blanc avant fusion:", len(white_lines), "lignes, SHA",
      sha256(W)[:16])
if sha256(W) != EXPECTED["white"]:
    fail("SHA du livre blanc != attendu 680e89a7...")
if len(white_lines) != 28865 + 1:  # split ajoute une derniere ligne vide
    fail(f"lignes attendues 28866 (split), lues {len(white_lines)}")

ins = (AMEL / "insertion_figures.md").read_text(encoding="utf-8")
if sha256(AMEL / "insertion_figures.md") != EXPECTED["insertion"]:
    fail("SHA insertion_figures.md != attendu")
mat = (AMEL / "matrice_preuves.md").read_text(encoding="utf-8")
if sha256(AMEL / "matrice_preuves.md") != EXPECTED["matrice"]:
    fail("SHA matrice_preuves.md != attendu")
man = (AMEL / "figures" / "MANIFESTE.md").read_text(encoding="utf-8")
if sha256(AMEL / "figures" / "MANIFESTE.md") != EXPECTED["manifeste"]:
    fail("SHA MANIFESTE.md != attendu")
print("SHAs d'entree OK : livre blanc, insertion, matrice, manifeste")

# --- 2. Manifeste des figures : fichier -> SHA PNG ------------------------
man_shas = {}
for m in re.finditer(r"\| `?(fig_[a-z0-9_.-]+\.png)`? \|[^|]*\|[^|]*\|[^|]*\|[^|]*\| `([0-9a-f]{64})`", man):
    man_shas[m.group(1)] = m.group(2)
print("entrees MANIFESTE:", len(man_shas))
if len(man_shas) != 37:
    fail(f"MANIFESTE : {len(man_shas)} entrees, 37 attendues")
for fname, want in man_shas.items():
    p = AMEL / "figures" / fname
    if not p.exists():
        fail(f"PNG manquant : {fname}")
    if sha256(p) != want:
        fail(f"SHA PNG != manifeste : {fname}")
print("37 PNG verifies contre le MANIFESTE")

# --- 3. Blocs d'insertion : 17 sections, 37 blocs -------------------------
sec_re = re.compile(r"^## .* — §8\.(\d+)\s*$")
fence_re = re.compile(r"^```markdown\s*$")
fig_blocks = {}  # section -> [(titre_figure, [lignes])]
cur_sec = None
cur_title = None
lines = ins.split("\n")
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
            fail("cloture de bloc manquante")
        imgs = [l for l in buf if l.startswith("![")]
        caps = [l for l in buf if l.startswith("**Figure —")]
        if len(imgs) != 1 or len(caps) != 1:
            fail(f"bloc {cur_sec} / {cur_title} : {len(imgs)} images, {len(caps)} legendes")
        png = re.search(r"\(figures/(fig_[a-z0-9_.-]+\.png)\)", imgs[0])
        if not png or png.group(1) not in man_shas:
            fail(f"bloc {cur_sec} : image non referencee au MANIFESTE : {imgs[0][:80]}")
        fig_blocks[cur_sec].append((cur_title, buf))
        i = j + 1
        continue
    i += 1
if sorted(fig_blocks) != sorted(PAIRS):
    fail(f"sections d'insertion {sorted(fig_blocks)} != paires {sorted(PAIRS)}")
total_blocks = sum(len(v) for v in fig_blocks.values())
print("blocs figures:", total_blocks, "sur", len(fig_blocks), "sections")
if total_blocks != 37:
    fail(f"blocs figures : {total_blocks}, 37 attendus")
for s, v in sorted(fig_blocks.items()):
    print(f"  §{s} : {len(v)} figure(s)")

# --- 4. Section §8.104 depuis matrice_preuves.md --------------------------
mat_lines = mat.split("\n")
if not mat_lines[0].startswith("# Matrice des preuves"):
    fail("matrice : premiere ligne inattendue")
mat_lines[0] = ("### 8.104 Matrice des preuves — les 17 paires jugées "
                "contre le nul (28 novembre 2026)")
# renumerotation des sous-titres ## -> ## 8.104.N
sub_map = {
    "## En-tête — provenance et méthode": "## 8.104.1 — En-tête — provenance et méthode",
    "## Matrice complète — une seule table": "## 8.104.2 — Matrice complète — une seule table",
    "## Totaux (recomptés à partir de la table ci-dessus, sans recalcul des valeurs)":
        "## 8.104.3 — Totaux (recomptés à partir de la table ci-dessus, sans recalcul des valeurs)",
    "## Ce qui manque, et pourquoi (lacunes nommées, pas comblées)":
        "## 8.104.4 — Ce qui manque, et pourquoi (lacunes nommées, pas comblées)",
    "## Placement recommandé": "## 8.104.5 — Placement recommandé (recommandation suivie)",
    "## Provenance de cette compilation": "## 8.104.6 — Provenance de cette compilation",
}
renamed = 0
for k, v in enumerate(mat_lines):
    if v in sub_map:
        mat_lines[k] = sub_map[v]
        renamed += 1
if renamed != 6:
    fail(f"sous-titres §8.104 renommes : {renamed}, 6 attendus")
note = ("*Note de fusion (28 nov. 2026) : cette compilation a été fusionnée "
        "comme §8.104, suivant la recommandation de placement en fin de "
        "section ; le renvoi sans chiffre a été ajouté après la table du §6.*")
mat_lines.insert(1, "")
mat_lines.insert(2, note)
# suppression de la derniere ligne vide eventuelle puis marqueur de fin
while mat_lines and mat_lines[-1] == "":
    mat_lines.pop()
mat_lines.append("")
mat_lines.append("— Fin de la §8.104. —")
print("§8.104 preparee :", len(mat_lines), "lignes")

# --- 5. Ancres dans le livre blanc ---------------------------------------
def find_unique(pat, what):
    hits = [k for k, l in enumerate(white_lines) if re.match(pat, l)]
    if len(hits) != 1:
        fail(f"{what} : {len(hits)} occurrences, 1 attendue")
    return hits[0]

def find_next_heading(start):
    for k in range(start + 1, len(white_lines)):
        if re.match(r"^### 8\.\d+ ", white_lines[k]):
            return k
    fail("titre de section suivante introuvable")

# positions des titres de paires
anchors = {}
for s in PAIRS:
    anchors[s] = find_unique(rf"^### {re.escape(s)} ", f"titre §{s}")
anchor_85 = find_unique(r"^### 8\.5 ", "ancre §8.5")
# marqueurs de fin (quand ils existent)
markers = {}
for s in PAIRS:
    hits = [k for k, l in enumerate(white_lines)
            if l == f"— Fin de la §{s}. —"]
    if len(hits) == 1:
        markers[s] = hits[0]
    elif len(hits) > 1:
        fail(f"marqueur §{s} : {len(hits)} occurrences")
print("marqueurs de fin trouves :", sorted(markers))
no_marker = [s for s in PAIRS if s not in markers]
print("sections sans marqueur (insertion avant titre suivant) :", no_marker)

# --- 6. Insertions, de la fin vers le debut -------------------------------
# chaque insertion = (index_ligne, [lignes a inserer avant])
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
# §8.104 avant l'ancre §8.5
ops.append((anchor_85, mat_lines + [""]))
# tri descendant pour ne pas decaler les ancres
ops.sort(key=lambda t: -t[0])
for idx, block in ops:
    white_lines[idx:idx] = block

# --- 7. Ligne 110 au §7 (apres la ligne 109) ------------------------------
idx109 = None
for k, l in enumerate(white_lines):
    if l.startswith("| 109 |"):
        idx109 = k
        break
if idx109 is None:
    fail("ligne 109 du §7 introuvable")
cells109 = [c for c in white_lines[idx109].split("|")]
if len(cells109) != 5:  # '', ' 109 ', ' date ', ' texte ', ''
    fail(f"ligne 109 : {len(cells109)} champs, 5 attendus (3 cellules)")
row110 = ("| 110 | 28 nov. 2026 | **Matrice de preuves — les 17 paires jugées "
         "contre le nul (§8.104)** (table 17 lignes × 7 colonnes : verdict "
         "classique (graine 42) 12/17, à 10 nuls 6 SOLIDES / 6 FRAGILES / "
         "5 NON, à 200 nuls 6 SOLIDES / 5 FRAGILES / 5 NON sur 16 paires "
         "jugées (GSE313117 non consolidée) ; tests directs et survie quand "
         "mesurés ; lacunes nommées « non mesuré ». Compilation en lecture "
         "seule du livre blanc SHA 680e89a7… ; figures des paires insérées "
         "dans leurs sections. Détail au §8.104. |")
white_lines.insert(idx109 + 1, row110)
print("ligne 110 du §7 ajoutee")

# --- 8. Renvoi apres la table du §6 ----------------------------------------
idx6 = None
for k, l in enumerate(white_lines):
    if l.startswith("| Aucun remède démontré par le pipeline |"):
        idx6 = k
        break
if idx6 is None:
    fail("derniere ligne de la table §6 introuvable")
referral = ("Matrice complète des 17 paires (verdicts classique, à 10 et "
            "200 nuls, tests directs, survie) : voir §8.104.")
white_lines.insert(idx6 + 1, referral)
print("renvoi §8.104 ajoute apres la table du §6")

# --- 9. Verifications post-fusion -----------------------------------------
text2 = "\n".join(white_lines)
n_doubled = len(re.findall(r"^### 8\.8\.", text2, flags=re.M))
n_img = len(re.findall(r"!\[.*\]\(figures/fig_[a-z0-9_.-]+\.png\)", text2))
n_mark104 = text2.count("— Fin de la §8.104. —")
n_head104 = len(re.findall(r"^### 8\.104 ", text2, flags=re.M))
n_row110 = text2.count("| 110 | 28 nov. 2026 |")
n_ref = text2.count("voir §8.104.")
n_ligne7 = text2.count("## Ligne §7")
n_ligne7_avant = white.count("## Ligne §7")
print("verifications : titres doubles =", n_doubled,
      "| images figures =", n_img,
      "| marqueur §8.104 =", n_mark104,
      "| titre §8.104 =", n_head104,
      "| ligne 110 =", n_row110,
      "| renvoi §6 =", n_ref,
      "| 'Ligne §7' avant/apres =", n_ligne7_avant, "/", n_ligne7)
if n_doubled != 0 or n_img != 37 or n_mark104 != 1 or n_head104 != 1:
    fail("verification post-fusion echouee (titres/images/§8.104)")
if n_row110 != 1 or n_ref != 1 or n_ligne7 != n_ligne7_avant:
    fail("verification post-fusion echouee (§7/§6)")

# --- 10. Ecriture ----------------------------------------------------------
BACKUP.write_text(white, encoding="utf-8")
W.write_text(text2, encoding="utf-8")
print("sauvegarde :", BACKUP)
print("livre blanc fusionne :", len(white_lines), "lignes, SHA",
      sha256(W))
print("FUSION TERMINEE")
