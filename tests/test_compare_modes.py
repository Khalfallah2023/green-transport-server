"""
Tests pour compare_transport_modes
"""
import pytest
from src.tools.compare_modes import compare_transport_modes


def test_compare_basic():
    """Test comparaison basique"""
    result = compare_transport_modes(100)
    
    # Vérifie la structure
    assert "comparison" in result
    assert "greenest" in result
    assert "most_polluting" in result
    
    # Vérifie qu'il y a 5 modes
    assert len(result["comparison"]) == 5


def test_greenest_is_bike():
    """Test que le vélo est toujours le plus vert"""
    result = compare_transport_modes(50)
    assert result["greenest"] == "bike"


def test_most_polluting_is_plane():
    """Test que l'avion est le plus polluant"""
    result = compare_transport_modes(100)
    assert result["most_polluting"] == "plane"


def test_comparison_values():
    """Test les valeurs exactes pour 100 km"""
    result = compare_transport_modes(100)
    
    modes_dict = {item["mode"]: item["co2_kg"] for item in result["comparison"]}
    
    assert modes_dict["car"] == 21.0
    assert modes_dict["plane"] == 25.5
    assert modes_dict["train"] == 4.0
    assert modes_dict["bus"] == 8.0
    assert modes_dict["bike"] == 0.0


def test_comparison_sorted():
    """Test que la comparaison est triée du plus vert au plus polluant"""
    result = compare_transport_modes(100)
    
    emissions = [item["co2_kg"] for item in result["comparison"]]
    assert emissions == sorted(emissions)


def test_zero_distance():
    """Test avec distance nulle"""
    result = compare_transport_modes(0)
    assert all(item["co2_kg"] == 0.0 for item in result["comparison"])


def test_negative_distance():
    """Test distance négative"""
    with pytest.raises(ValueError):
        compare_transport_modes(-100)