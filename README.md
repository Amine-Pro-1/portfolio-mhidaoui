# Portfolio mhidaoui.fr

Sources du portfolio [mhidaoui.fr](https://mhidaoui.fr), publié avec WordPress.

| Fichier | Rôle |
| --- | --- |
| `contenu.py` | Textes des comptes rendus, compétences, certifications et sources de veille |
| `construire.py` | Génère un aperçu HTML et les blocs WordPress (`wordpress.json`) |
| `style.css` | Mise en forme, avec thème clair et sombre |
| `cv.py` | Génère le CV en PDF |

## Utilisation

```bash
python construire.py          # crée le dossier apercu/
pip install reportlab
python cv.py                  # polices Calibri de Windows
```

Le tableau de synthèse et le graphique des compétences sont calculés à partir des comptes rendus.
