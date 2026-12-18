import argparse, json, sys
from .core import DEMO, analyze, chart_svg
from .server import serve

TITLES = {"en": "ARA 1622 — Evolution Timeline (demo, 2026-12-18)", "pt": "ARA 1622 — Linha do Tempo da Evolução (demo, 2026-12-18)", "es": "ARA 1622 — Línea de Tiempo de la Evolución (demo, 2026-12-18)"}
LABELS = {"en": {"m1": "Nearest milestone", "m2": "Distance to focus", "m3": "Older milestones", "m4": "Younger milestones", "origin_life": "Origin of life", "oxygen": "Oxygen atmosphere", "eukaryotes": "Eukaryote cells", "cambrian": "Cambrian explosion", "tetrapods": "Tetrapods on land", "dinosaurs": "First dinosaurs", "birds": "First birds", "kpg": "Asteroid ends non-avian dinosaurs", "hominins": "Hominin lineage splits", "sapiens": "Homo sapiens", "precambrian": "Precambrian", "paleozoic": "Paleozoic", "mesozoic": "Mesozoic", "cenozoic": "Cenozoic"}, "pt": {"m1": "Marco mais próximo", "m2": "Distância ao foco", "m3": "Marcos mais antigos", "m4": "Marcos mais recentes", "origin_life": "Origem da vida", "oxygen": "Atmosfera com oxigênio", "eukaryotes": "Células eucariontes", "cambrian": "Explosão cambriana", "tetrapods": "Tetrápodes em terra", "dinosaurs": "Primeiros dinossauros", "birds": "Primeiras aves", "kpg": "Asteroide encerra dinossauros não aviários", "hominins": "Linhagem hominínea se separa", "sapiens": "Homo sapiens", "precambrian": "Pré-cambriano", "paleozoic": "Paleozoico", "mesozoic": "Mesozoico", "cenozoic": "Cenozoico"}, "es": {"m1": "Hito más cercano", "m2": "Distancia al enfoque", "m3": "Hitos más antiguos", "m4": "Hitos más recientes", "origin_life": "Origen de la vida", "oxygen": "Atmósfera con oxígeno", "eukaryotes": "Células eucariotas", "cambrian": "Explosión cámbrica", "tetrapods": "Tetrápodos en tierra", "dinosaurs": "Primeros dinosaurios", "birds": "Primeras aves", "kpg": "El asteroide acaba con los dinosaurios no avianos", "hominins": "Se separa el linaje hominino", "sapiens": "Homo sapiens", "precambrian": "Precámbrico", "paleozoic": "Paleozoico", "mesozoic": "Mesozoico", "cenozoic": "Cenozoico"}}

def show(summary, lang="en"):
    labels = LABELS.get(lang, LABELS["en"])
    print(TITLES.get(lang, TITLES["en"]))
    for m in summary["metrics"]:
        print(f"- {labels.get(m['id'], m['id']):<28} {m['value']} {m['unit']}")
    for r in summary["rows"]:
        value = labels.get(r["value_key"], r["value"]) if r.get("value_key") else r["value"]
        note = labels.get(r["note_id"], "") if r.get("note_id") else ""
        print(f"  {labels.get(r['id'], r['id']):<28} {value} {r['unit']}" + (f" — {note}" if note else ""))

def main(argv=None):
    argv = list(sys.argv[1:] if argv is None else argv)
    if argv and argv[0] in ("--version", "version"):
        print("ara1622 1.0.0"); return 0
    ap = argparse.ArgumentParser(prog="ara1622")
    ap.add_argument("cmd", nargs="?", default="demo",
                    choices=["demo", "analyze", "analisar", "grafico", "serve"])
    ap.add_argument("arg", nargs="?")
    ap.add_argument("--lang", default="en", choices=["en", "pt", "es"])
    a = ap.parse_args(argv)
    try:
        if a.cmd == "demo":
            show(analyze(DEMO), a.lang); return 0
        if a.cmd in ("analyze", "analisar"):
            if not a.arg:
                print("usage: ara1622 analyze exemplo/foco.json", file=sys.stderr); return 2
            with open(a.arg, encoding="utf-8") as f:
                show(analyze(json.load(f)), a.lang)
            return 0
        if a.cmd == "grafico":
            out = a.arg or "assets/grafico.svg"
            with open(out, "w", encoding="utf-8") as f:
                f.write(chart_svg())
            print("wrote", out); return 0
        if a.cmd == "serve":
            serve(); return 0
    except (ValueError, OSError) as e:
        print("error:", e, file=sys.stderr); return 1
    return 2
