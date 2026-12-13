# Application Todo CLI pour la formation

## Origine

- Projet : [maryamsohail32/todo-cli](https://github.com/maryamsohail32/todo-cli)
- Version importée : `b747d08375124f482a3a64586212ebcd42404f06`
- Licence : le README du projet original indique MIT.

Les fichiers de l'application et des tests ont été copiés sans modification. Ce dossier ne contient pas le dépôt Git d'origine.

## Utilisation

Depuis Git Bash, dans ce dossier :

```bash
python Todo.py
```

Le menu permet d'ajouter et d'afficher des tâches, de les terminer et de les supprimer. Il enregistre les données dans `tasks.json` dans le dossier courant.

Pour lancer les tests existants, `pytest` doit être installé dans l'environnement Python :

```bash
python -m pytest test_todo.py -v
```

**Attention : les tests d'origine suppriment `tasks.json` dans le dossier courant avant et après chaque test.** Ne les lancez pas dans un dossier contenant des données à conserver. Leur isolation doit être corrigée avant utilisation en formation.

Le projet original ne fournit pas de pipeline Jenkins ; celui-ci devra être préparé séparément et adapté à l'agent Jenkins choisi.
