# Guide d'installation

## Prérequis

- Python 3.10 ou supérieur
- pip
- Node.js (pour MCP Inspector)

## Étapes d'installation

### 1. Installer Python et créer un environnement virtuel
```bash
python --version  # Vérifier la version
python -m venv venv
source venv/bin/activate  # Linux/Mac
# ou
venv\Scripts\activate  # Windows
```

### 2. Installer le projet
```bash
pip install -e .
```

### 3. Vérifier l'installation
```bash
python -m src.server --help
```

### 4. Installer MCP Inspector (optionnel)
```bash
npm install -g @modelcontextprotocol/inspector
```

## Dépannage

### Erreur: Module 'mcp' not found
```bash
pip install mcp
```

### Erreur: Python version

Assurez-vous d'utiliser Python 3.10+:
```bash
python --version
```