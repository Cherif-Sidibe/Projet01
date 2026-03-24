# Edu.CRM : Gestion scolaire

## Lancer le projet

### 1. Installer les dépendances

```bash
pip install flask
```

### 2. Se placer dans le bon dossier

```bash
cd edu.crm
```

### 3. Lancer le serveur

```bash
python run.py
```

### 4. Ouvrir dans le navigateur

[http://127.0.0.1:5001/auth/login](http://127.0.0.1:5001/auth/login)

### Comptes disponibles

| Login   | Mot de passe |
|---------|--------------|
| admin   | 1234         |
| cherif  | 1234         |
| aminata | 1234         |

---

### Reponse au question

### Pourquoi utiliser Application Factory ?

L'Application Factory (`create_app()`) permet de créer l'instance Flask à la demande plutôt qu'au démarrage global.
Cela évite les imports circulaires (les blueprints sont enregistrés à l'intérieur de la fonction), permet de lancer plusieurs instances avec des configurations différentes (test, production), et facilite l'écriture de tests unitaires isolés.

### Pourquoi séparer routes et services ?

Les routes gèrent uniquement le HTTP : recevoir une requête, appeler le service, retourner une réponse.
Les services contiennent la logique métier : validation, manipulation des données, règles de gestion.
Cette séparation rend le code plus lisible, plus facile à tester, et évite de mélanger deux responsabilités différentes dans un même fichier.

### Que se passe-t-il si un blueprint n'est pas enregistré ?

Ses routes n'existent pas dans l'application. Toute tentative d'accès retourne une erreur 404, et `url_for()` vers une route de ce blueprint lève une `BuildError`. Le blueprint doit obligatoirement être passé à `app.register_blueprint()` dans `create_app()` pour être actif.

### Pourquoi utiliser url_prefix ?

Le `url_prefix` évite les conflits de noms entre blueprints et organise les URLs logiquement.
Par exemple, `/students/`, `/teachers/` et `/courses/` ont chacun leur propre espace d'URL.
Sans prefix, deux blueprints pourraient déclarer la même route `/` et entrer en conflit.

### Où doit se trouver la logique métier ?

Dans les **services** (`app/services/`), jamais dans les routes ni dans les templates.
La route se limite à extraire les données de la requête et appeler le service. Le service effectue le traitement (filtrage, calcul, modification des données). Cette règle garantit que la logique reste réutilisable et testable indépendamment du contexte HTTP.
