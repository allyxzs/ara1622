<p align="center"><img src="assets/demo.gif" alt="ARA 1622 demo" width="720"></p>

<p align="center"><img src="assets/logo.svg" alt="ARA 1622 logo" width="120"></p>

# ARA 1622 — Linha do Tempo da Evolução

**Quatro bilhões de anos numa árvore ramificada — solte um alfinete e conheça os vizinhos no tempo profundo.**

[English](README.md) · [Português](README.pt-BR.md) · [Español](README.es.md)

![CI](https://github.com/allyxzs/ara1622/actions/workflows/ci.yml/badge.svg)

## O que faz

O ARA 1622 posiciona um momento de foco (milhões de anos atrás) numa linha do tempo embutida com dez marcos da evolução, da origem da vida ao Homo sapiens: encontra o marco mais próximo, sua era, quantos marcos são mais antigos ou mais recentes, e lista a árvore inteira com idades em gráfico de escala logarítmica.

- Árvore da vida ramificada, não uma régua reta
- Marco mais próximo e contagens de mais antigos/recentes para qualquer foco
- Interface trilíngue EN (padrão) / PT / ES com preferência salva

## Interface

![ARA 1622](assets/print.png)

## Gráfico gerado pelo próprio código

![chart](assets/grafico.svg)

## Como rodar localmente

Sem dependências externas. Só biblioteca padrão. (Python)

```bash
./bin/ara1622 demo
./bin/ara1622 analyze exemplo/foco.json
./bin/ara1622 grafico assets/grafico.svg
./bin/ara1622 serve   # http://127.0.0.1:16220
make check
```

Campos de entrada: `focus_mya (milhões de anos atrás, 0-4600)`. CLI accepts `--lang en|pt|es`.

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

## Entrada de exemplo

See [`exemplo/`](exemplo/) — dados fictícios e fixos (data de referência 2026-12-18), totalmente offline.

## API local

| Method | Route | Description |
|---|---|---|
| GET | `/api/health` | `{"ok":true,"agente":"ara1622","porta":16220}` |
| GET | `/api/demo` | resumo determinístico da demo |
| POST | `/api/analyze` | analisa a entrada JSON |

## Testes

```bash
make test
make check   # testes + diff byte a byte do gráfico + demo + exemplo
```

## Privacidade

Roda só em `127.0.0.1`, offline, sem telemetria, sem CDN e sem nuvem. Seus dados nunca saem da sua máquina. A interface é trilíngue (EN padrão, PT, ES) com a preferência salva em `localStorage`.

## Limites honestos

As idades dos marcos são valores arredondados de livro-texto; as datações seguem melhorando e várias origens ainda são debatidas. A seleção natural é explicada, não simulada aqui, e a linha do tempo é apoio de estudo, não referência de paleontologia.

## Licença

MIT © 2026 allyxzs. See [LICENSE](LICENSE).
