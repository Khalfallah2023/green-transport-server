"""
Tool 4 (Bonus): Suggérer une alternative plus écologique et intelligente
"""

from ..constants import EMISSION_FACTORS


# Vitesses moyennes estimées (km/h)
AVERAGE_SPEEDS = {
    "car": 50,
    "plane": 600,
    "train": 60,
    "bus": 25,
    "bike": 15
}

# Configuration des règles par distance
DISTANCE_RULES = [
    # (distance_max, modes_préférés, modes_exclus)
    (2, ["bike"], ["plane", "train"]),           # Très courte distance
    (10, ["bike", "bus"], ["plane", "train"]),   # Courte distance
    (30, ["bus", "train"], ["plane"]),           # Distance moyenne
    (100, ["train"], ["bike"]),                  # Longue distance
    (500, ["train"], ["bike", "bus"]),           # Très longue distance
    (float('inf'), ["plane", "train"], ["bike", "bus"])  # Très très longue
]

# Scores de praticité par mode (0-10)
PRACTICALITY_SCORES = {
    "car": 8,
    "plane": 6,
    "train": 9,
    "bus": 7,
    "bike": 8
}

# Coût relatif par km (échelle 1-10)
COST_PER_KM = {
    "car": 5,
    "plane": 10,
    "train": 4,
    "bus": 3,
    "bike": 1
}


def get_preferred_modes(distance_km: float) -> tuple:
    """Retourne les modes préférés et exclus selon la distance"""
    for max_dist, preferred, excluded in DISTANCE_RULES:
        if distance_km <= max_dist:
            return preferred, excluded
    return [], []


def calculate_score(mode: str, distance_km: float, emissions_savings_percent: float, 
                   time_ratio: float, preferred_modes: list, excluded_modes: list) -> float:
    """
    Calcule un score global pour chaque alternative.
    Plus le score est élevé, meilleure est l'alternative.
    """
    # Composantes du score
    eco_score = emissions_savings_percent  # 0-100
    practicality = PRACTICALITY_SCORES[mode]  # 0-10
    cost_efficiency = 10 - COST_PER_KM[mode]  # 0-9 (inversé)
    time_penalty = max(0, 10 - (time_ratio - 1) * 20)  # Pénalité si trop lent
    
    # Bonus/Malus selon les règles de distance
    distance_bonus = 0
    if mode in preferred_modes:
        distance_bonus = 30
    elif mode in excluded_modes:
        distance_bonus = -50
    
    # Formule pondérée
    total_score = (
        eco_score * 0.4 +           # 40% écologie
        practicality * 5 +           # 25% praticité (5*10 = 50 max)
        cost_efficiency * 3 +        # 15% coût (3*9 = 27 max)
        time_penalty * 2 +           # 10% temps (2*10 = 20 max)
        distance_bonus               # 10% règles de distance
    )
    
    return total_score


def suggest_alternative(distance_km: float, current_mode: str, 
                       max_time_ratio: float = 2.0,
                       prioritize_cost: bool = False,
                       prioritize_time: bool = False) -> dict:
    """
    Suggère une alternative plus écologique ET intelligente.
    
    Args:
        distance_km: Distance du trajet en kilomètres
        current_mode: Mode de transport actuel
        max_time_ratio: Ratio de temps maximum acceptable (défaut: 2.0x)
        prioritize_cost: Si True, privilégie les options économiques
        prioritize_time: Si True, privilégie les options rapides
    
    Returns:
        Dict contenant les informations sur l'alternative suggérée
    """
    if current_mode not in EMISSION_FACTORS:
        raise ValueError(f"Mode de transport invalide: {current_mode}")
    
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative")
    
    # Cas particulier : distance nulle
    if distance_km == 0:
        return {
            "current_mode": current_mode,
            "current_emissions": 0,
            "suggested_mode": None,
            "message": "Aucun déplacement nécessaire"
        }
    
    current_emissions = distance_km * EMISSION_FACTORS[current_mode]
    current_time = distance_km / AVERAGE_SPEEDS[current_mode]
    max_acceptable_time = current_time * max_time_ratio
    
    # Obtenir les modes préférés selon la distance
    preferred_modes, excluded_modes = get_preferred_modes(distance_km)
    
    # Trouver les alternatives
    alternatives = []
    for mode, factor in EMISSION_FACTORS.items():
        if mode == current_mode:
            continue
        
        # Vérifier si le mode est plus écologique
        if factor >= EMISSION_FACTORS[current_mode]:
            continue
        
        # Calculer le temps de trajet
        travel_time = distance_km / AVERAGE_SPEEDS[mode]
        
        # Vérifier le temps (sauf si mode fortement préféré)
        if travel_time > max_acceptable_time and mode not in preferred_modes:
            continue
        
        # Calculer les métriques
        emissions = distance_km * factor
        savings = current_emissions - emissions
        savings_percent = (savings / current_emissions * 100) if current_emissions > 0 else 0
        time_ratio = travel_time / current_time
        
        # Calculer le score global
        score = calculate_score(
            mode, distance_km, savings_percent, 
            time_ratio, preferred_modes, excluded_modes
        )
        
        # Ajuster selon les priorités utilisateur
        if prioritize_cost:
            score += (10 - COST_PER_KM[mode]) * 10
        if prioritize_time:
            score -= (time_ratio - 1) * 50
        
        alternatives.append({
            "mode": mode,
            "emissions": emissions,
            "savings_kg": savings,
            "savings_percent": savings_percent,
            "travel_time_hours": travel_time,
            "time_ratio": time_ratio,
            "cost_level": COST_PER_KM[mode],
            "practicality": PRACTICALITY_SCORES[mode],
            "score": score,
            "is_preferred": mode in preferred_modes
        })
    
    if not alternatives:
        return {
            "current_mode": current_mode,
            "current_emissions": round(current_emissions, 2),
            "suggested_mode": None,
            "suggested_emissions": None,
            "savings_kg": 0,
            "savings_percent": 0,
            "message": f"Aucune alternative trouvée pour {distance_km} km. {current_mode} est déjà optimal ou aucune option n'est pratique."
        }
    
    # Trier par score
    alternatives.sort(key=lambda x: x["score"], reverse=True)
    best = alternatives[0]
    
    # Générer un message explicatif
    reason = []
    if best["is_preferred"]:
        reason.append(f"distance idéale pour {best['mode']}")
    if best["savings_percent"] > 70:
        reason.append(f"réduction majeure des émissions ({best['savings_percent']:.0f}%)")
    if best["time_ratio"] < 1.2:
        reason.append("temps de trajet similaire")
    if best["cost_level"] <= 3:
        reason.append("option économique")
    
    message = f"Recommandé car : {', '.join(reason)}" if reason else None
    
    return {
        "current_mode": current_mode,
        "current_emissions": round(current_emissions, 2),
        "current_time_hours": round(current_time, 2),
        "suggested_mode": best["mode"],
        "suggested_emissions": round(best["emissions"], 2),
        "suggested_time_hours": round(best["travel_time_hours"], 2),
        "time_increase_percent": round((best["time_ratio"] - 1) * 100, 1),
        "savings_kg": round(best["savings_kg"], 2),
        "savings_percent": round(best["savings_percent"], 1),
        "cost_level": best["cost_level"],
        "practicality_score": best["practicality"],
        "recommendation_reason": message,
        "other_options": [
            {
                "mode": alt["mode"],
                "savings_percent": round(alt["savings_percent"], 1),
                "time_ratio": round(alt["time_ratio"], 2),
                "cost_level": alt["cost_level"]
            }
            for alt in alternatives[1:3]  # Top 2-3
        ]
    }