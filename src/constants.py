"""
Constantes pour les calculs d'émissions de CO2
"""

# Facteurs d'émission en kg CO2 par km
EMISSION_FACTORS = {
    "car": 0.21,
    "plane": 0.255,
    "train": 0.04,
    "bus": 0.08,
    "bike": 0.0
}

# Autres constantes
CO2_ABSORBED_PER_TREE_PER_YEAR = 25  # kg CO2/an
WEEKS_PER_YEAR = 52
DEFAULT_DAYS_PER_WEEK = 5

# Modes de transport disponibles
TRANSPORT_MODES = list(EMISSION_FACTORS.keys())