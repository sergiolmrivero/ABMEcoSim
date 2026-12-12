# -*- coding: utf-8 -*-
"""
Tests for the ABMEcoSim package (__init__.py): metadata and public names
"""

import tomllib
from pathlib import Path

import pytest

import ABMEcoSim

PUBLIC_NAMES = [
    "Simulation",
    "Schedule", "EventSchedule", "MixedSchedule", "ScheduleCreator",
    "Scenario", "ScenarioCreator",
    "Agent", "DiscreteEventAgent", "EventAgent", "AgentPopulationCreator", "AgentCreator",
    "Space", "SpaceCreator",
    "Event",
    "EntityVarsCreator", "EntityVar",
    "normalize_scenarios_defs", "normalize_scenarios", "normalize_model_defs",
    "Observer", "ObserverCreator",
    "make_config_json", "generate_config_file",
]


@pytest.mark.parametrize("name", PUBLIC_NAMES)
def test_public_name_exported(name):
    assert callable(getattr(ABMEcoSim, name))


def test_event_is_the_event_class():
    from ABMEcoSim.event import Event
    assert ABMEcoSim.Event is Event


def test_default_role_exported():
    assert ABMEcoSim.DEFAULT_ROLE == "default"


def test_metadata():
    assert ABMEcoSim.__title__ == "ABMEcoSim"
    assert ABMEcoSim.__license__ == "GPL-3.0"
    assert "Sergio Rivero" in ABMEcoSim.__copyright__


def test_pyproject_reads_version_from_package():
    # __version__ is the single source of the version: pyproject.toml declares
    # it dynamic and setuptools reads it from ABMEcoSim.__version__
    pyproject = Path(__file__).resolve().parents[1] / "pyproject.toml"
    with open(pyproject, "rb") as f:
        config = tomllib.load(f)
    assert "version" in config["project"]["dynamic"]
    assert config["tool"]["setuptools"]["dynamic"]["version"] == {"attr": "ABMEcoSim.__version__"}
    assert ABMEcoSim.__version__
