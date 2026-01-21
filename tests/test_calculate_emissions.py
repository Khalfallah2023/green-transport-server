"""
Tests pour calculate_trip_emissions
"""
import pytest
from src.tools.calculate_emissions import calculate_trip_emissions


def test_car_emissions():
    """Test calcul émissions voiture"""
    result = calculate_trip_emissions(100, "car")
    assert result["co2_kg"] == 21.0
    assert result["transport_mode"] == "car"
    assert result["distance_km"] == 100


def test_plane_emissions():
    """Test calcul émissions avion"""
    result = calculate_trip_emissions(1000, "plane")
    assert result["co2_kg"] == 255.0
    assert result["transport_mode"] == "plane"


def test_train_emissions():
    """Test calcul émissions train"""
    result = calculate_trip_emissions(200, "train")
    assert result["co2_kg"] == 8.0
    assert result["transport_mode"] == "train"


def test_bus_emissions():
    """Test calcul émissions bus"""
    result = calculate_trip_emissions(50, "bus")
    assert result["co2_kg"] == 4.0
    assert result["transport_mode"] == "bus"


def test_bike_zero_emissions():
    """Test que le vélo a 0 émission"""
    result = calculate_trip_emissions(30, "bike")
    assert result["co2_kg"] == 0.0
    assert result["transport_mode"] == "bike"


def test_zero_distance():
    """Test avec distance nulle"""
    result = calculate_trip_emissions(0, "car")
    assert result["co2_kg"] == 0.0


def test_invalid_mode():
    """Test mode de transport invalide"""
    with pytest.raises(ValueError):
        calculate_trip_emissions(100, "rocket")


def test_negative_distance():
    """Test distance négative"""
    with pytest.raises(ValueError):
        calculate_trip_emissions(-50, "car")