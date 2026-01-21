"""
Tests pour yearly_commute_impact
"""
import pytest
from src.tools.yearly_impact import yearly_commute_impact


def test_yearly_impact_basic():
    """Test calcul impact annuel basique"""
    result = yearly_commute_impact(10, "car", 5)
    
    # Vérifie la structure
    assert "daily_co2_kg" in result
    assert "weekly_co2_kg" in result
    assert "yearly_co2_kg" in result
    assert "equivalent_trees" in result


def test_yearly_impact_car():
    """Test calcul pour voiture: 10 km, 5 jours/semaine"""
    result = yearly_commute_impact(10, "car", 5)
    
    # 10 km * 2 (aller-retour) * 0.21 = 4.2 kg/jour
    assert result["daily_co2_kg"] == 4.2
    
    # 4.2 * 5 = 21 kg/semaine
    assert result["weekly_co2_kg"] == 21.0
    
    # 21 * 52 = 1092 kg/an
    assert result["yearly_co2_kg"] == 1092.0
    
    # 1092 / 25 ≈ 43.68 arbres
    assert result["equivalent_trees"] == pytest.approx(43.68, rel=0.01)


def test_yearly_impact_train():
    """Test calcul pour train: 50 km, 5 jours/semaine"""
    result = yearly_commute_impact(50, "train", 5)
    
    # 50 * 2 * 0.04 = 4 kg/jour
    assert result["daily_co2_kg"] == 4.0
    
    # 4 * 5 = 20 kg/semaine
    assert result["weekly_co2_kg"] == 20.0
    
    # 20 * 52 = 1040 kg/an
    assert result["yearly_co2_kg"] == 1040.0
    
    # 1040 / 25 = 41.6 arbres
    assert result["equivalent_trees"] == pytest.approx(41.6, rel=0.01)


def test_yearly_impact_bike():
    """Test que le vélo a 0 émission"""
    result = yearly_commute_impact(20, "bike", 5)
    
    assert result["daily_co2_kg"] == 0.0
    assert result["weekly_co2_kg"] == 0.0
    assert result["yearly_co2_kg"] == 0.0
    assert result["equivalent_trees"] == 0.0


def test_yearly_impact_3_days():
    """Test avec 3 jours par semaine"""
    result = yearly_commute_impact(10, "car", 3)
    
    # 10 * 2 * 0.21 = 4.2 kg/jour
    assert result["daily_co2_kg"] == 4.2
    
    # 4.2 * 3 = 12.6 kg/semaine
    assert result["weekly_co2_kg"] == 12.6
    
    # 12.6 * 52 = 655.2 kg/an
    assert result["yearly_co2_kg"] == 655.2


def test_default_days():
    """Test valeur par défaut (5 jours)"""
    result = yearly_commute_impact(10, "car")
    assert result["weekly_co2_kg"] == 21.0


def test_invalid_mode():
    """Test mode invalide"""
    with pytest.raises(ValueError):
        yearly_commute_impact(10, "spaceship", 5)


def test_negative_distance():
    """Test distance négative"""
    with pytest.raises(ValueError):
        yearly_commute_impact(-10, "car", 5)


def test_invalid_days():
    """Test nombre de jours invalide"""
    with pytest.raises(ValueError):
        yearly_commute_impact(10, "car", -1)
    
    with pytest.raises(ValueError):
        yearly_commute_impact(10, "car", 8)