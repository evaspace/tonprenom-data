# tonprenom-data

[English](#english) · [Français](#français) · [中文](#中文) · [Русский](#русский)

<img src="docs/marie-jean-kevin-emma.png" width="820" alt="Births per year in France from 1900 to 2025 for Marie, Jean, Kevin and Emma, drawn from data/prenoms_par_annee.csv: Marie falls from 52 000 in 1901, Jean peaks at 53 000 in 1946, Kevin peaks around 13 000 in 1991, Emma reaches about 7 000 in the 2000s">

## Français
Naissances par prénom en France de 1900 à 2025, en CSV prêts à l'emploi. Explore chaque prénom sur [tonprenom.pierref.eu](https://tonprenom.pierref.eu) (courbe, carte par département, prénoms proches).

| Fichier | Contenu |
|---|---|
| `data/prenoms_totaux.csv` | 43 449 prénoms : naissances depuis 1900 et part de garçons (0 = que des filles, 1 = que des garçons). |
| `data/prenoms_par_annee.csv` | Naissances par année (1900-2025) et par sexe, pour les prénoms d'au moins 100 naissances. |

API JSON gratuite, sans clé : `https://tonprenom.pierref.eu/data/n/<prenom>.json` (par exemple `louis`), environ 1 requête par seconde.
Régénérer depuis les JSON du site : `python3 export.py DOSSIER`.

## English
Births per first name in France, 1900-2025, as ready-to-use CSV. Nothing to install, the files load from their address:

```python
import pandas as pd
base = "https://raw.githubusercontent.com/evaspace/tonprenom-data/HEAD/data/"
names = pd.read_csv(base + "prenoms_par_annee.csv", keep_default_na=False)
names[names.prenom == "EMMA"]
```

| File | Content |
|---|---|
| `data/prenoms_totaux.csv` | 43,449 names. `prenom`: name, `naissances_depuis_1900`: births since 1900, `part_garcons`: share of boys (0 = only girls, 1 = only boys). |
| `data/prenoms_par_annee.csv` | Names with at least 100 births. `prenom`: name, `sexe`: M or F, then one column of births per year, 1900 to 2025. |

Browse every name on [tonprenom.pierref.eu](https://tonprenom.pierref.eu). Free JSON API, no key: `https://tonprenom.pierref.eu/data/n/<name>.json`.

## 中文
1900 至 2025 年法国每个名字的出生人数，CSV 格式，可直接使用。在 [tonprenom.pierref.eu](https://tonprenom.pierref.eu) 查看每个名字的统计。免费 JSON API，无需密钥：`https://tonprenom.pierref.eu/data/n/<名字>.json`。

## Русский
Число рождений по именам во Франции за 1900–2025 годы в готовых CSV-файлах. Статистика по каждому имени: [tonprenom.pierref.eu](https://tonprenom.pierref.eu). Бесплатный JSON API без ключа: `https://tonprenom.pierref.eu/data/n/<имя>.json`.

## Source et licence
Données : INSEE, fichier des prénoms (édition 2025), [Licence Ouverte / Etalab 2.0](https://www.etalab.gouv.fr/licence-ouverte-open-licence/). Toute réutilisation doit citer l'INSEE. Les effectifs sont ceux de la base Tonprénom, construite à partir de ce fichier. Préparation : [Morgan Pierrefeu](https://pierref.eu).
