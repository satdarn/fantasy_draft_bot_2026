import pytest
from datetime import datetime
from src.fantasy.data.synthetic_historical import get_synthetic_historical_stats
from src.fantasy.league.scoring import ScoringEngine
from src.fantasy.players.models import Position

def test_historical_stat_retrieval():
    manager = get_synthetic_historical_stats()
    engine = ScoringEngine()

    # Check Mahomes W1
    stats_w1 = manager.get_stats_for_player("p1", season=2025, week=1)
    assert len(stats_w1) == 1
    points = engine.calculate_points(stats_w1[0].stats, Position.QB)
    # 300 * 0.04 + 2 * 4 + 1 * -2 = 12 + 8 - 2 = 18
    assert points == 18.0

    # Check CMC W1
    stats_cmc_w1 = manager.get_stats_for_player("p16", season=2025, week=1)
    assert len(stats_cmc_w1) == 1
    points_cmc = engine.calculate_points(stats_cmc_w1[0].stats, Position.RB)
    # 100 * 0.1 + 1 * 6 + 5 * 1 + 40 * 0.1 = 10 + 6 + 5 + 4 = 25
    assert points_cmc == 25.0

def test_historical_filtering():
    manager = get_synthetic_historical_stats()

    # Total stats for Mahomes
    assert len(manager.get_stats_for_player("p1")) == 4
    # Season 2025
    assert len(manager.get_stats_for_player("p1", season=2025)) == 4
    # Non-existent season
    assert len(manager.get_stats_for_player("p1", season=2024)) == 0
