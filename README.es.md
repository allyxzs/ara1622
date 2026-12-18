<p align="center"><img src="assets/demo.gif" alt="ARA 1622 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1622 logo" width="120"></p>

# ARA 1622 — Línea de Tiempo de la Evolución

**Cuatro mil millones de años en un árbol ramificado: deja un marcador y conoce a tus vecinos en el tiempo profundo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1622/actions/workflows/ci.yml/badge.svg)

## Qué hace

ARA 1622 sitúa un momento de enfoque (millones de años atrás) en una línea de tiempo integrada con diez hitos de la evolución, del origen de la vida a Homo sapiens: encuentra el hito más cercano, su era, cuántos hitos son más antiguos o más recientes, y lista todo el árbol con edades en un gráfico de escala logarítmica.

- Árbol de la vida ramificado, no una regla recta
- Hito más cercano y conteos de más antiguos/recientes para cualquier enfoque
- Interfaz trilingüe EN (predeterminado) / PT / ES con preferencia guardada

## Interfaz

![ARA 1622](assets/print.png)

## Gráfico generado por el propio código

![chart](assets/grafico.svg)

## Cómo ejecutarlo localmente

Sin dependencias externas. Solo biblioteca estándar. (Python)

```bash
./bin/ara1622 demo
./bin/ara1622 analyze exemplo/foco.json
./bin/ara1622 grafico assets/grafico.svg
./bin/ara1622 serve   # http://127.0.0.1:16220
make check
```

Campos de entrada: `focus_mya (millones de años atrás, 0-4600)`. CLI accepts `--lang en|pt|es`.

## Demo determinística

```text
ARA 1622 — Evolution Timeline (demo, 2026-12-18)
- Nearest milestone            66.0 Mya
- Distance to focus            0.0 Mya
- Older milestones             7 
- Younger milestones           2 
  Origin of life               3800.0 Mya — Precambrian
  Oxygen atmosphere            2400.0 Mya — Precambrian
  Eukaryote cells              2100.0 Mya — Precambrian
  Cambrian explosion           541.0 Mya — Paleozoic
  Tetrapods on land            375.0 Mya — Paleozoic
  First dinosaurs              240.0 Mya — Mesozoic
  First birds                  150.0 Mya — Mesozoic
  Asteroid ends non-avian dinosaurs 66.0 Mya — Mesozoic
  Hominin lineage splits       7.0 Mya — Cenozoic
  Homo sapiens                 0.3 Mya — Cenozoic
```

## Entrada de ejemplo

See [`exemplo/`](exemplo/) — datos ficticios y fijos (fecha de referencia 2026-12-18), totalmente sin conexión.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1622","porta":16220}` |
| GET | `/api/demo` | resumen determinístico de la demo |
| POST | `/api/analyze` | analiza la entrada JSON |

## Pruebas

```bash
make test
make check   # pruebas + diff byte a byte del gráfico + demo + ejemplo
```

## Privacidad

Se ejecuta solo en `127.0.0.1`, sin conexión, sin telemetría, sin CDN y sin nube. Tus datos nunca salen de tu máquina. La interfaz es trilingüe (EN predeterminado, PT, ES) con la preferencia guardada en `localStorage`.

## Límites honestos

Las edades de los hitos son valores redondeados de libro de texto; las dataciones siguen mejorando y varios orígenes aún se debaten. La selección natural se explica, no se simula aquí, y la línea de tiempo es apoyo de estudio, no referencia de paleontología.

## Licencia

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
