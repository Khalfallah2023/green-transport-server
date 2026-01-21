from ..constants import EMISSION_FACTORS


def calculate_trip_emissions(distance_km: float, transport_mode: str) -> dict:
    """
    Calcule les émissions CO2 d'un trajet.
    
    Args:
        distance_km: Distance du trajet en kilomètres
        transport_mode: Mode de transport ("car", "plane", "train", "bus", "bike")
    
    Returns:
        Dict contenant co2_kg, transport_mode, et distance_km
    
    Raises:
        ValueError: Si le mode de transport est invalide
    """
    if transport_mode not in EMISSION_FACTORS:
        raise ValueError(
            f"Mode de transport invalide: {transport_mode}. "
            f"Modes valides: {list(EMISSION_FACTORS.keys())}"
        )
    
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative")
    
    emission_factor = EMISSION_FACTORS[transport_mode]
    co2_kg = distance_km * emission_factor
    
    return {
        "co2_kg": round(co2_kg, 2),
        "transport_mode": transport_mode,
        "distance_km": distance_km
    }