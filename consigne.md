#  Organisation GitHub 

Salut tout le monde, voici comment on va s'organiser sur GitHub pour travailler efficacement sans se marcher dessus.

Le lien du repo :

```bash
git  clone https://github.com/Cherif-Sidibe/Projet01
```

## Règle des branches

Chacun travaille **uniquement sur sa propre branche**. Personne ne pousse directement sur `main`.Pour le nom de la branche cest votre nom + votre numero par exemple moi = cherif_3

## Workflow quotidien

Avant de coder, récupérez les dernières mises à jour :

```bash
git pull origin main
```

Commitez régulièrement avec des messages clairs :

```bash
git add .
git commit -m "students: ajout route /students/create"
git push origin feature/ma-branche
```

## Pull Requests

Quand ta partie est terminée, ouvre une **Pull Request** vers `main` sur GitHub et signale le dans le groupe les autre vont lire si c'est bon, on merge .
