# Gestion de Stock - Documentation

## 📋 Vue d'ensemble

Logiciel de gestion de stock développé en Python avec **PySide6** (interface graphique Qt).

Le projet propose une interface utilisateur moderne et professionnelle inspirée de Microsoft Word, avec des pages de connexion, de bienvenue et d'accueil.

---

## 📁 Structure du projet

```
GP/
├── accueil.py         # Page d'accueil principale
├── bienvenue.py       # Page de bienvenue
├── login_page.py      # Page de connexion
└── README.md          # Cette documentation
```

---

## 🔧 Dépendances

Installez les dépendances requises :

```bash
pip install PySide6 qtawesome
```

**Dépendances principales :**
- `PySide6` : Framework Qt pour Python (interface graphique)
- `qtawesome` : Bibliothèque d'icônes Font Awesome pour Qt (optionnel)

---

## 📄 Description des fichiers

### 1. **bienvenue.py** - Page de Bienvenue
- **Classe principale** : `WelcomeStockWindow`
- **Résolution** : 600 × 450 pixels
- **Fonctionnalités** :
  - Message de bienvenue avec icône
  - Affichage du nom du logiciel : "Logiciel de Gestion de Stock"
  - Bouton "Commencer" pour démarrer l'application
  - Design moderne avec effet d'ombre et thème bleu/blanc
  - Icône de boîtes (Font Awesome) si qtawesome est disponible

**Styles appliqués** :
- Fond bleu foncé (`#1a237e`) pour les boutons
- Texte gris (`#546e7a`) pour les descriptions
- Effet d'ombre portée pour la carte principale

---

### 2. **accueil.py** - Page d'Accueil
- **Classe principale** : `WelcomeWindow`
- **Résolution** : 1100 × 750 pixels
- **Composants** :
  - **Barre latérale (Sidebar)** : Menu avec icônes et animations
  - **Zone de contenu scrollable** : Contenu principal
  - **Sections** :
    - Salutation personnalisée
    - Modèles/Templates disponibles
    - Fichiers récents (placeholder)

**Classes utilitaires** :
- `SidebarItem` : Bouton de menu avec icône et effet de sélection
- `TemplateCard` : Carte de template (160 × 200 pixels)

**Animations** :
- Animations d'entrée des éléments au démarrage
- Effets de transition lors de la navigation

**Style** :
- Palette Microsoft Word-like
- Icônes bleues (`#2B579A`)
- Design professionnel et épuré

---

### 3. **login.py** - Page de Connexion
- **Classe principale** : `LoginPage`
- **Résolution** : 450 × 600 pixels
- **Formulaire d'authentification** :
  - Champ Email/Nom d'utilisateur avec icône
  - Champ Mot de passe avec icône et bouton affichage/masquage
  - Bouton "Se connecter" pour l'authentification
  - Icônes Font Awesome pour chaque champ

**Fonctionnalités** :
- Toggle pour afficher/masquer le mot de passe
- Validation des champs avant soumission
- Gestion des champs sensibles
- Structures de validation prêtes pour implémentation

**Design** :
- Dégradé bleu professionnel (`#1a237e` → `#283593`)
- Carte de connexion centrée avec ombre portée
- Icônes cohérentes avec la palette du projet
- Espacements et alignements optimisés
- Couleur primaire `#1a237e` alignée avec bienvenue.py

---

## 🚀 Utilisation

### Démarrer l'application

Pour lancer l'application :

```bash
python bienvenue.py
# ou
python accueil.py
# ou
python login_page.py
```

### Flow d'application typique

1. **bienvenue.py** → Page d'accueil / Bienvenue
2. **login_page.py** → Authentification utilisateur
3. **accueil.py** → Interface principale de gestion

---

## 🎨 Caractéristiques du design

### Palette de couleurs
| Élément | Couleur | Utilisation |
|---------|---------|-------------|
| Primaire | `#1a237e` | Boutons, en-têtes, icônes actives |
| Primaire claire | `#283593` | Survol boutons, gradient secondaire |
| Bleu foncé | `#0d1449` | États pressés des boutons |
| Texte principal | `#333333` | Contenu |
| Texte secondaire | `#546e7a` | Descriptions |
| Icônes inactives | `#7B8794` | Icônes non actives |
| Fond | `#f5f7fb` | Arrière-plan |
| Blanc | `#FFFFFF` | Cartes, surfaces |

### Typographie
- **Police** : Segoe UI
- **Titres** : 28px, Gras
- **Texte** : 11-16px

### Effets
- Ombres portées pour profondeur
- Animations d'opacity
- Effets de survol sur les boutons
- Bordures arrondies (8-15px)

---

## 📦 Spécifications techniques

### Framework
- **Qt Version** : PySide6 (dernière version compatible Python 3.8+)
- **Python** : 3.8+

### Résolutions
- Bienvenue : Fenêtre fixe (600 × 450)
- Accueil : Fenêtre redimensionnable (1100 × 750)
- Connexion : Fenêtre fixe (450 × 600)

### Gestion des icônes
- Qt Awesome optionnel pour les icônes Font Awesome
- Fallback gracieux si non disponible

---

## 🔌 Points d'intégration

Les pages actuelles sont des **templates UI** prêts pour :
- ✅ Connexion à une base de données
- ✅ Implémentation de la logique métier
- ✅ Intégration d'un système d'authentification
- ✅ Gestion du stock (affichage/modification)

---

## 📝 Améliorations futures

- [ ] Implémenter la logique de connexion
- [ ] Ajouter une base de données
- [ ] Développer les pages de gestion du stock
- [ ] Ajouter des rapports et exportations
- [ ] Système de multi-utilisateurs avec permissions
- [ ] Tests unitaires et intégration

---

## 👤 Auteur

Projet de Gestion de Stock | Développé en Python

---

## 📄 Licence

À définir selon vos besoins

---

**Dernière mise à jour** : 06 janvier 2026
