# Advent of Code

Mes solutions aux puzzles de l'[Advent of Code](https://adventofcode.com/), en Python, gérées avec [uv](https://docs.astral.sh/uv/).

## Installation

Il faut [uv](https://docs.astral.sh/uv/getting-started/installation/). Ensuite :

```bash
uv sync
```

uv installe la bonne version de Python (voir `.python-version`), crée le `.venv` et y installe le package `adventofcode` ainsi que les outils de développement.

## Structure

```
adventofcode/
├── pyproject.toml          # config du projet, des dépendances et de Ruff
├── inputs/                 # inputs personnels, ignorés par git
│   └── 2026/day01.txt
├── src/adventofcode/       # le package : tout le code vit ici
│   ├── __init__.py         # main(), le point d'entrée en ligne de commande
│   └── y2026/              # une année = un sous-package
│       └── day01_*.py      # une solution par jour
└── tests/
    └── y2026/              # tests et exemples des énoncés
```

## Inputs

Les inputs sont personnels à chaque joueur et l'Advent of Code demande de ne pas les publier. Ils ne sont donc pas dans le repo : télécharge le tien sur le site et range-le dans `inputs/<année>/dayXX.txt` (par exemple `inputs/2026/day01.txt`).

## Commandes

| Commande | Rôle |
|---|---|
| `uv run adventofcode` | lance le point d'entrée `main()` |
| `uv run ruff format` | formate le code |
| `uv run ruff check` | signale les problèmes de code (`--fix` pour corriger) |
