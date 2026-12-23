from datetime import datetime
from src.fantasy.data.historical import HistoricalDataManager, HistoricalStat
from src.fantasy.league.scoring import PlayerStats

def get_synthetic_historical_stats() -> HistoricalDataManager:
    manager = HistoricalDataManager()

    # Simulate stats for Patrick Mahomes (p1) - QB
    # Season 2025, Weeks 1-4
    mahomes_stats = [
        PlayerStats(passing_yards=300, passing_tds=2, interceptions=1), # W1
        PlayerStats(passing_yards=250, passing_tds=1, interceptions=0), # W2
        PlayerStats(passing_yards=350, passing_tds=3, interceptions=2), # W3
        PlayerStats(passing_yards=280, passing_tds=2, interceptions=0), # W4
    ]

    for i, stats in enumerate(mahomes_stats, 1):
        manager.add_stat(HistoricalStat(
            player_id="p1",
            week=i,
            season=2025,
            stats=stats,
            date=datetime(2025, 9, i * 7)
        ))

    # Simulate stats for Christian McCaffrey (p16) - RB
    # Season 2025, Weeks 1-4
    cmc_stats = [
        PlayerStats(rushing_yards=100, rushing_tds=1, receptions=5, receiving_yards=40), # W1
        PlayerStats(rushing_yards=80, rushing_tds=0, receptions=4, receiving_yards=30),  # W2
        PlayerStats(rushing_yards=120, rushing_tds=2, receptions=6, receiving_yards=60), # W3
        PlayerStats(rushing_yards=90, rushing_tds=1, receptions=3, receiving_yards=20),  # W4
    ]

    for i, stats in enumerate(cmc_stats, 1):
        manager.add_stat(HistoricalStat(
            player_id="p16",
            week=i,
            season=2025,
            stats=stats,
            date=datetime(2025, 9, i * 7)
        ))

    return manager
