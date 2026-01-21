from ..constants import EMISSION_FACTORS, TRANSPORT_MODES


def compare_transport_modes(distance_km: float) -> dict:
    """
    Compare les émissions de tous les modes pour une même distance.
    
    Args:
        distance_km: Distance du trajet en kilomètres
    
    Returns:
        Dict contenant comparison (liste), greenest (str), et most_polluting (str)
    """
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative")
    
    # Calculer les émissions pour chaque mode
    comparison = []
    for mode in TRANSPORT_MODES:
        co2_kg = distance_km * EMISSION_FACTORS[mode]
        comparison.append({
            "mode": mode,
            "co2_kg": round(co2_kg, 2)
        })
    
    # Trier par émissions pour trouver le meilleur et le pire
    sorted_comparison = sorted(comparison, key=lambda x: x["co2_kg"])
    
    greenest = sorted_comparison[0]["mode"]
    most_polluting = sorted_comparison[-1]["mode"]
    
    return {
        "comparison": comparison,
        "greenest": greenest,
        "most_polluting": most_polluting
    }