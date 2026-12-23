from dataclasses import dataclass
from typing import List, Dict
from datetime import datetime
from src.fantasy.league.scoring import PlayerStats
from src.fantasy.players.models import Player

@dataclass(frozen=True)
class HistoricalStat:
    player_id: str
    week: int
    season: int
    stats: PlayerStats
    date: datetime

class HistoricalDataManager:
    def __init__(self):
        # Map of player_id -> list of stats sorted by week/season
        self.player_history: Dict[str, List[HistoricalStat]] = {}

    def add_stat(self, stat: HistoricalStat):
        if stat.player_id not in self.player_history:
            self.player_history[stat.player_id] = []
        self.player_history[stat.player_id].append(stat)
        # Ensure sorted by season then week
        self.player_history[stat.player_id].sort(key=lambda x: (x.season, x.week))

    def get_stats_for_player(self, player_id: str, season: int = None, week: int = None) -> List[HistoricalStat]:
        history = self.player_history.get(player_id, [])
        if season is not None:
            history = [s for s in history if s.season == season]
        if week is not None:
            history = [s for s in history if s.week == week]
        return history

    def get_average_points(self, player_id: str, scoring_engine, season: int = None) -> float:
        stats_list = self.get_stats_for_player(player_id, season=season)
        if not stats_list:
            return 0.0

        # We need the player's position for scoring, but the engine handles that internally
        # if we pass the position. For simplicity, let's assume the engine
        # can be extended to take the player object.

        total_points = 0.0
        count = 0
        # This is a bit clunky because we don't have the player object here.
        # In a real system, we'd lookup the player's position.
        # For now, we'll pass the position to the function or store it.
        return 0.0 # To be implemented with position context
