from __future__ import annotations

import pytest

from starter import (
    celsius_to_fahrenheit,
    celsius_to_kelvin,
    fahrenheit_to_celsius,
    kelvin_to_celsius,
)


# ---------- fahrenheit_to_celsius ----------

def test_fahrenheit_to_celsius_freezing():
    assert fahrenheit_to_celsius(32) == pytest.approx(0.0)


def test_fahrenheit_to_celsius_boiling():
    assert fahrenheit_to_celsius(212) == pytest.approx(100.0)


def test_fahrenheit_to_celsius_body_temp():
    assert fahrenheit_to_celsius(98.6) == pytest.approx(37.0)


def test_fahrenheit_to_celsius_negative():
    # -40 F is the famous crossover point where F and C agree
    assert fahrenheit_to_celsius(-40) == pytest.approx(-40.0)


def test_fahrenheit_to_celsius_returns_float():
    assert isinstance(fahrenheit_to_celsius(32), float)


# ---------- celsius_to_fahrenheit ----------

def test_celsius_to_fahrenheit_freezing():
    assert celsius_to_fahrenheit(0) == pytest.approx(32.0)


def test_celsius_to_fahrenheit_boiling():
    assert celsius_to_fahrenheit(100) == pytest.approx(212.0)


def test_celsius_to_fahrenheit_room_temp():
    assert celsius_to_fahrenheit(20) == pytest.approx(68.0)


def test_celsius_to_fahrenheit_negative():
    assert celsius_to_fahrenheit(-40) == pytest.approx(-40.0)


def test_celsius_to_fahrenheit_returns_float():
    assert isinstance(celsius_to_fahrenheit(0), float)


# ---------- celsius_to_kelvin ----------

def test_celsius_to_kelvin_freezing():
    assert celsius_to_kelvin(0) == pytest.approx(273.15)


def test_celsius_to_kelvin_boiling():
    assert celsius_to_kelvin(100) == pytest.approx(373.15)


def test_celsius_to_kelvin_absolute_zero():
    assert celsius_to_kelvin(-273.15) == pytest.approx(0.0)


def test_celsius_to_kelvin_returns_float():
    assert isinstance(celsius_to_kelvin(0), float)


# ---------- kelvin_to_celsius ----------

def test_kelvin_to_celsius_freezing():
    assert kelvin_to_celsius(273.15) == pytest.approx(0.0)


def test_kelvin_to_celsius_boiling():
    assert kelvin_to_celsius(373.15) == pytest.approx(100.0)


def test_kelvin_to_celsius_absolute_zero():
    assert kelvin_to_celsius(0) == pytest.approx(-273.15)


def test_kelvin_to_celsius_returns_float():
    assert isinstance(kelvin_to_celsius(273.15), float)


# ---------- round trips ----------

def test_roundtrip_fahrenheit_celsius():
    for f in [0, 32, 100, 212, -40, 98.6]:
        assert fahrenheit_to_celsius(celsius_to_fahrenheit(f)) == pytest.approx(f)


def test_roundtrip_celsius_kelvin():
    for c in [-273.15, 0, 25, 100, 500]:
        assert kelvin_to_celsius(celsius_to_kelvin(c)) == pytest.approx(c)
