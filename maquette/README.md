# 📘 Edu.CRM - Système de Gestion Scolaire

## 📖 Description
Edu.CRM est une application web de gestion scolaire permettant d'administrer les étudiants, enseignants et cours d'un établissement éducatif.

## 🚀 Comment commencer

### Étape 1 : Ouvrir la page de connexion
Double-cliquez sur **`connexion.html`** pour lancer l'application.

**Identifiants de test :**
- Email : `admin@educrm.com`
- Mot de passe : `admin123`

### Étape 2 : Naviguer dans l'application
Une fois connecté, utilisez le menu latéral gauche pour accéder aux différentes sections :
- 📊 **Tableau de bord** : vue d'ensemble de l'établissement
- 👥 **Étudiants** : gestion des étudiants (liste, ajout, suppression)
- 👨‍🏫 **Enseignants** : gestion des enseignants
- 📚 **Cours** : gestion des cours offerts

## 📁 Structure des fichiers

```
Edu.CRM/
├── connexion.html          # Page de connexion
├── tableau-de-bord.html    # Page d'accueil / Dashboard
├── etudiants.html          # Gestion des étudiants
├── enseignants.html        # Gestion des enseignants
├── cours.html              # Gestion des cours
├── style.css               # Feuille de style commune
└── README.md               # Ce fichier
```

## 🎨 Design et Interface

- **Header commun** : présent en haut de chaque page
- **Sidebar navigation** : menu latéral consistant sur toutes les pages
- **Footer commun** : présent en bas de chaque page
- **Design responsive** : adapté aux mobiles, tablettes et ordinateurs
- **Couleurs principales** : vert (#2f8b63), blanc, noir

## 💡 Fonctionnalités

### Tableau de bord
- Statistiques globales (nombre d'étudiants, enseignants, cours)
- Liste des derniers étudiants ajoutés
- Liste des derniers cours enregistrés

### Étudiants
- Affichage de tous les étudiants (12 au total)
- Tableau avec : ID, Nom, Email, Matières/Cours, Actions
- Bouton pour ajouter un nouvel étudiant
- Formulaire d'ajout rapide
- Bouton de suppression pour chaque étudiant

### Enseignants
- Affichage de tous les enseignants (7 au total)
- Tableau avec : Nom, Email, Spécialité, Actions
- Bouton pour ajouter un nouvel enseignant
- Formulaire d'ajout rapide
- Bouton de suppression pour chaque enseignant

### Cours
- Affichage de tous les cours (3 au total)
- Tableau avec : Identifiant, Cours, Enseignant, Étudiants, Action
- Bouton pour créer un nouveau cours
- Formulaire de création rapide
- Lien de suppression pour chaque cours

## 🔐 Sécurité

**Note :** Ceci est une interface statique HTML/CSS. Pour un usage réel, vous devez ajouter :
- Une authentification backend (PHP, Python, Node.js, etc.)
- Une base de données (MySQL, PostgreSQL, etc.)
- Une API REST pour manipuler les données
- Une validation côté serveur

## 📦 Technologie

- **HTML5** : structure des pages
- **CSS3** : mise en forme et design responsive
- **Flexbox & CSS Grid** : mise en page moderne

## 🛠️ Customisation

Pour modifier les couleurs, les fonts ou le layout, éditez **`style.css`**.

### Couleurs principales
- Primaire : `#2f8b63` (vert)
- Danger : `#ef4a48` (rouge)
- Background : `#f4f7fb` (gris clair)
- Texte : `#2b3a4a` (noir)

## 📞 Support

Besoin d'aide ? Vérifiez :
1. Que le fichier `style.css` est dans le même dossier que les fichiers HTML
2. Que tous les liens de navigation fonctionnent correctement
3. Que vous utilisez un navigateur moderne (Chrome, Firefox, Safari, Edge)

---

**Version** : 1.0  
**Dernière mise à jour** : 22 mars 2026  
**Projet** : Partie 5 - HTML & CSS du projet de groupe Edu.CRM


  <a href="tableau-de-bord.html" class="btn">Accéder au tableau de bord  
</a>