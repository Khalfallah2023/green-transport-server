# Guide de test

## Tester avec MCP Inspector

### 1. Lancer MCP Inspector
```bash
npx @modelcontextprotocol/inspector python -m src.server
```

### 2. Tests à effectuer

#### Test 1: calculate_trip_emissions
```json
{
  "distance_km": 50,
  "transport_mode": "car"
}
```

Résultat attendu: `{"co2_kg": 10.5, ...}`

#### Test 2: compare_transport_modes
```json
{
  "distance_km": 100
}
```

Résultat attendu: Liste avec bike comme greenest et plane comme most_polluting

#### Test 3: yearly_commute_impact
```json
{
  "distance_km": 10,
  "transport_mode": "car",
  "days_per_week": 5
}
```

Résultat attendu: Impact annuel calculé avec équivalent arbres

## Tests unitaires
```bash
pytest tests/ -v
```

## Tests manuels

### Test avec Python
```python
from src.tools.calculate_emissions import calculate_trip_emissions

result = calculate_trip_emissions(100, "car")
print(result)
```
```

---

### **11. `.gitignore`**
```
# Python
__pycache__/
*.py[cod]
*$py.class
*.so
.Python
venv/
env/
ENV/
build/
develop-eggs/
dist/
downloads/
eggs/
.eggs/
lib/
lib64/
parts/
sdist/
var/
wheels/
*.egg-info/
.installed.cfg
*.egg

# IDEs
.vscode/
.idea/
*.swp
*.swo
*~

# OS
.DS_Store
Thumbs.db

# Tests
.pytest_cache/
.coverage
htmlcov/