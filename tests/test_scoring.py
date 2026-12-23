import pytest
from src.fantasy.league.scoring import ScoringEngine, PlayerStats
from src.fantasy.players.models import Position

def test_qb_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(passing_yards=300, passing_tds=2, interceptions=1)
    # 300 * 0.04 = 12
    # 2 * 4 = 8
    # 1 * -2 = -2
    # Total = 18
    assert engine.calculate_points(stats, Position.QB) == 18.0

def test_rb_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(rushing_yards=100, rushing_tds=1, fumbles_lost=1)
    # 100 * 0.1 = 10
    # 1 * 6 = 6
    # 1 * -2 = -2
    # Total = 14
    assert engine.calculate_points(stats, Position.RB) == 14.0

def test_wr_ppr_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(receiving_yards=80, receptions=6, receiving_tds=1)
    # 80 * 0.1 = 8
    # 6 * 1 = 6
    # 1 * 6 = 6
    # Total = 20
    assert engine.calculate_points(stats, Position.WR) == 20.0

def test_kicker_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(pat_made=2, fg_0_39=1, fg_40_49=1, fg_miss=1)
    # 2 * 1 = 2
    # 1 * 3 = 3
    # 1 * 4 = 4
    # 1 * -1 = -1
    # Total = 8
    assert engine.calculate_points(stats, Position.K) == 8.0

def test_defense_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(sacks=3, interceptions_def=1, points_allowed=10, yards_allowed=250)
    # 3 * 1 = 3
    # 1 * 2 = 2
    # 10 pts allowed: 7-13 range = 3
    # 250 yds allowed: 200-299 range = 2
    # Total = 10
    assert engine.calculate_points(stats, Position.DST) == 10.0

def test_return_td_scoring():
    engine = ScoringEngine()
    stats = PlayerStats(return_tds=1)
    # 1 * 6 = 6
    assert engine.calculate_points(stats, Position.RB) == 6.0
