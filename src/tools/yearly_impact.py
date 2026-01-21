"""
Tool 3: Calculer l'impact annuel d'un trajet domicile-travail
"""

from ..constants import (
    EMISSION_FACTORS,
    CO2_ABSORBED_PER_TREE_PER_YEAR,
    WEEKS_PER_YEAR,
    DEFAULT_DAYS_PER_WEEK
)


def yearly_commute_impact(
    distance_km: float,
    transport_mode: str,
    days_per_week: int = DEFAULT_DAYS_PER_WEEK
) -> dict:
    """
    Calcule l'impact annuel d'un trajet domicile-travail.
    
    Args:
        distance_km: Distance aller simple en kilomètres
        transport_mode: Mode de transport
        days_per_week: Nombre de jours par semaine (défaut: 5)
    
    Returns:
        Dict contenant daily_co2_kg, weekly_co2_kg, yearly_co2_kg, et equivalent_trees
    """
    if transport_mode not in EMISSION_FACTORS:
        raise ValueError(
            f"Mode de transport invalide: {transport_mode}. "
            f"Modes valides: {list(EMISSION_FACTORS.keys())}"
        )
    
    if distance_km < 0:
        raise ValueError("La distance ne peut pas être négative")
    
    if days_per_week < 0 or days_per_week > 7:
        raise ValueError("Le nombre de jours par semaine doit être entre 0 et 7")
    
    emission_factor = EMISSION_FACTORS[transport_mode]
    
    # Calcul aller-retour quotidien
    daily_distance = distance_km * 2
    daily_co2_kg = daily_distance * emission_factor
    
    # Calcul hebdomadaire
    weekly_co2_kg = daily_co2_kg * days_per_week
    
    # Calcul annuel
    yearly_co2_kg = weekly_co2_kg * WEEKS_PER_YEAR
    
    # Calcul équivalent arbres
    equivalent_trees = yearly_co2_kg / CO2_ABSORBED_PER_TREE_PER_YEAR
    
    return {
        "daily_co2_kg": round(daily_co2_kg, 2),
        "weekly_co2_kg": round(weekly_co2_kg, 2),
        "yearly_co2_kg": round(yearly_co2_kg, 2),
        "equivalent_trees": round(equivalent_trees, 1)
    }