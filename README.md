# Green Transport MCP Server 🌱🚗

Serveur MCP pour calculer et comparer les émissions CO2 des différents modes de transport.

## 🎯 Fonctionnalités

- **calculate_trip_emissions**: Calcule les émissions d'un trajet
- **compare_transport_modes**: Compare tous les modes de transport
- **yearly_commute_impact**: Calcule l'impact annuel des trajets domicile-travail
- **suggest_alternative** (bonus): Suggère une alternative plus écologique

## 📦 Installation
```bash
# Cloner le projet
git clone https://github.com/votre-username/green-transport-server.git
cd green-transport-server

# Créer un environnement virtuel
python -m venv venv
source venv/bin/activate  # Sur Windows: venv\Scripts\activate

# Installer les dépendances
pip install -e .
```

## 🚀 Utilisation

### Lancer le serveur
```bash
python -m src.server
```

### Tester avec MCP Inspector
```bash
npx @modelcontextprotocol/inspector python -m src.server
```

## 📊 Facteurs d'émission

| Mode | kg CO2/km |
|------|-----------|
| Voiture | 0.21 |
| Avion | 0.255 |
| Train | 0.04 |
| Bus | 0.08 |
| Vélo | 0.0 |

## 📝 Exemples

### Calculer les émissions d'un trajet en voiture de 100 km
```json
{
  "distance_km": 100,
  "transport_mode": "car"
}
```

Résultat:
```json
{
  "co2_kg": 21.0,
  "transport_mode": "car",
  "distance_km": 100
}
```

## 🧪 Tests
```bash
pytest tests/
```

## 📄 License

MIT