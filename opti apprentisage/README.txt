# 🚀 PC OPTIMIZER PRO - GUIDE D'INSTALLATION

## 📋 Sommaire
1. Installation
2. Lancer l'application
3. Compiler en .exe
4. Utilisation
5. Personnalisation
6. Dépannage

---

## 1️⃣ INSTALLATION

### Prérequis
- **Python 3.8+** installé sur votre système
  - Télécharger depuis: https://www.python.org/downloads/
  - ⚠️ IMPORTANT: Cochez "Add Python to PATH" lors de l'installation

### Étapes d'installation

#### Option A: Installation simple (Recommandée)
```bash
# 1. Ouvrir PowerShell ou Command Prompt
# 2. Naviguer vers le dossier du projet:
cd C:\Chemin\Vers\PC_Optimizer

# 3. Installer les dépendances:
pip install -r requirements.txt

# 4. Lancer l'application:
python pc_optimizer.py
```

#### Option B: Installation via script batch
```bash
# Double-cliquez simplement sur compile.bat
# Le script fera tout automatiquement
```

---

## 2️⃣ LANCER L'APPLICATION

### Depuis Python (Dev)
```bash
python pc_optimizer.py
```

### Depuis l'explorateur (après compilation)
```
Double-cliquez sur: PC_Optimizer_Pro.exe
```

---

## 3️⃣ COMPILER EN .EXE

### Méthode 1: Script Automatique (Recommandée)
```bash
# 1. Ouvrez compile.bat en tant qu'Administrateur
# 2. Laissez le script faire tout
# 3. L'exe sera dans le dossier: dist/PC_Optimizer_Pro.exe
```

### Méthode 2: Compilation Manuelle
```bash
# 1. Installer PyInstaller
pip install pyinstaller

# 2. Lancer la compilation
pyinstaller --onefile --windowed pc_optimizer.py

# 3. L'exe sera dans: dist/pc_optimizer.exe
```

### Options de Compilation Avancées
```bash
# Avec icône personnalisée
pyinstaller --onefile --windowed --icon=icon.ico pc_optimizer.py

# Version optimisée (plus petite)
pyinstaller --onefile --windowed --strip pc_optimizer.py

# Avec console cachée (vraiment discret)
pyinstaller --onefile --windowed --noconsole pc_optimizer.py
```

---

## 4️⃣ UTILISATION

### Interface Principale
```
┌─────────────────────────────────────────────┐
│     🚀 HYPER PC OPTIMIZER PRO              │
└─────────────────────────────────────────────┘
│ 
│  Sidebar gauche:
│  ├── ⚡ ALL (Tout Faire)        ← BOUTON PRINCIPAL
│  ├── ✓ Sélectionner tout
│  ├── ✗ Désélectionner tout
│  ├── 📊 Analyser
│  ├── 🎨 Thème
│  └── Catégories (10+)
│
│  Zone centrale:
│  └── Liste des options pour catégorie sélectionnée
│
└─────────────────────────────────────────────┘
```

### Étapes d'Optimisation

#### 1. Sélectionner les Optimisations
- Cliquez sur une **catégorie** à gauche
- Cochez les options que vous voulez
- Utilisez "Sélectionner tout" pour tout cocher

#### 2. Analyser (Optionnel)
- Cliquez sur **"📊 Analyser"** pour voir l'état de votre système
- Voir l'utilisation CPU, RAM, Disque
- Voir les processus lourds

#### 3. Lancer l'Optimisation
- Cliquez sur **"⚡ ALL (Tout Faire)"**
- Confirmez dans la popup
- Attendez que l'optimisation se termine
- Lisez le rapport final

### Catégories Disponibles (10+)

| Catégorie | Options | Fonction |
|-----------|---------|----------|
| 🗑️ Nettoyage | 5 | Supprimer les fichiers inutiles |
| ⚡ Performance | 6 | Booster la vitesse |
| 🔧 Système | 7 | Optimiser Windows |
| 🌐 Réseau | 5 | Améliorer la connexion |
| 💾 Disque dur | 5 | Nettoyer et optimiser |
| 🎮 Gaming | 5 | Booster les FPS |
| 🔐 Sécurité | 6 | Protéger votre vie privée |
| 📊 Monitoring | 4 | Analyser et surveiller |
| 🎨 Personnalisation | 4 | Personnaliser l'interface |
| ⚙️ Avancé | 7+ | Options techniques avancées |

---

## 5️⃣ PERSONNALISATION

### Ajouter des Optimisations

#### Dans le code (pc_optimizer.py)

1. Localiser la section `optimization_categories`:
```python
'🗑️ Nettoyage': [
    ('Vider le cache temporaire', 'clear_temp'),
    # Ajouter ici:
    ('Ma nouvelle option', 'ma_option'),
],
```

2. Ajouter la fonction d'exécution dans `execute_optimization()`:
```python
elif option_id == 'ma_option':
    self.ma_fonction()

def ma_fonction(self):
    """Description de ma fonction"""
    # Votre code ici
    pass
```

### Changer les Couleurs

Dans `__init__()`, modifier `theme_colors`:
```python
'dark': {
    'bg': '#1a1a1a',          # Fond noir
    'accent': '#00d4ff',       # Cyan
    'success': '#00ff88',      # Vert
    # ... etc
}
```

### Changer le Titre/Icône

```python
self.root.title("Votre Titre")
# Pour l'icône .exe: utiliser compile.bat avec --icon=votre_icon.ico
```

---

## 6️⃣ DÉPANNAGE

### Python n'est pas reconnu
```
❌ 'python' is not recognized as an internal or external command
```
**Solution:** 
- Réinstaller Python
- Cocher "Add Python to PATH"
- Redémarrer l'ordinateur

### Erreur de dépendances
```
❌ ModuleNotFoundError: No module named 'psutil'
```
**Solution:**
```bash
pip install psutil
```

### compile.bat ne marche pas
- Faire un clic droit → "Exécuter en tant qu'administrateur"
- Vérifier que Python est dans le PATH
- Essayer la compilation manuelle

### L'exe ne démarre pas
- Vérifier que tkinter est installé: `python -m tkinter`
- Recompiler avec: `pyinstaller --onefile --windowed --collect-all tkinter pc_optimizer.py`
- Utiliser une version Python récente (3.9+)

### Optimisations qui ne font rien
- Certaines optimisations nécessitent les droits administrateur
- Lancer l'exe en tant qu'administrateur
- Compléter les fonctions avec votre propre code

---

## 📝 STRUCTURE DU PROJET

```
PC_Optimizer/
├── pc_optimizer.py          ← Application principale
├── requirements.txt          ← Dépendances Python
├── compile.bat              ← Script de compilation
├── README.txt               ← Ce fichier
│
├── dist/                    ← Exécutables compilés
│   └── PC_Optimizer_Pro.exe
│
├── build/                   ← Fichiers de compilation
│   └── ...
│
└── __pycache__/            ← Cache Python
    └── ...
```

---

## 🎯 CONSEILS D'UTILISATION

### Pour de meilleures performances:
1. ✓ Fermer les programmes inutiles avant l'optimisation
2. ✓ Lancer en tant qu'administrateur
3. ✓ Ne pas interrompre pendant l'optimisation
4. ✓ Analyser avant et après pour voir les améliorations

### Sauvegarder avant les modifications:
```bash
# Créer un point de restauration Windows
Rechercher "Créer un point de restauration" → Créer
```

### Planifier les optimisations:
- Utiliser le Planificateur de tâches Windows
- Lancer `PC_Optimizer_Pro.exe` automatiquement chaque semaine

---

## 📞 SUPPORT

### Erreurs courantes et solutions:
- **GPU Not Found**: Normal si vous n'avez pas de GPU dédié
- **Access Denied**: Lancer en administrateur
- **File In Use**: Fermer les programmes qui les utilisent
- **Registry Error**: Windows Defender peut bloquer - ajouter à exclusions

---

## 🚀 VERSION AMÉLIORÉE

Pour une meilleure expérience:
1. Ajouter plus de catégories (70+ options)
2. Implémenter la planification automatique
3. Ajouter un système de backup
4. Créer des profils d'optimisation présets
5. Ajouter une base de données de résultats
6. Implémenter des graphiques de performance

---

## 📄 LICENCE

Libre d'utilisation et modification personnelle.

---

**Version 1.0** | 2024
🚀 HYPER PC OPTIMIZER PRO
Optimisez votre PC comme un pro!
