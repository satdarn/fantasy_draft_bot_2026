from dataclasses import dataclass, field
from typing import Optional
from src.fantasy.players.models import Position

@dataclass
class PlayerStats:
    # Passing
    passing_yards: float = 0.0
    passing_tds: int = 0
    interceptions: int = 0
    passing_two_pt: int = 0

    # Rushing
    rushing_yards: float = 0.0
    rushing_tds: int = 0
    rushing_two_pt: int = 0

    # Receiving
    receiving_yards: float = 0.0
    receptions: int = 0
    receiving_tds: int = 0
    receiving_two_pt: int = 0

    # Kicking
    pat_made: int = 0
    fg_miss: int = 0
    fg_0_39: int = 0
    fg_40_49: int = 0
    fg_50_59: int = 0
    fg_60_plus: int = 0

    # Defense
    sacks: int = 0
    interceptions_def: int = 0
    fumbles_recovered: int = 0
    safeties: int = 0
    points_allowed: Optional[int] = None
    yards_allowed: Optional[int] = None
    blocked_kicks: int = 0

    # Returns
    return_tds: int = 0 # All return TDs are 6 points
    two_pt_return: int = 0
    one_pt_safety: int = 0

    # General
    fumbles_lost: int = 0

class ScoringEngine:
    def calculate_points(self, stats: PlayerStats, position: Position) -> float:
        points = 0.0

        # Passing
        points += stats.passing_yards * 0.04
        points += stats.passing_tds * 4
        points += stats.interceptions * -2
        points += stats.passing_two_pt * 2

        # Rushing
        points += stats.rushing_yards * 0.1
        points += stats.rushing_tds * 6
        points += stats.rushing_two_pt * 2

        # Receiving
        points += stats.receiving_yards * 0.1
        points += stats.receptions * 1 # PPR
        points += stats.receiving_tds * 6
        points += stats.receiving_two_pt * 2

        # Kicking
        points += stats.pat_made * 1
        points += stats.fg_miss * -1
        points += stats.fg_0_39 * 3
        points += stats.fg_40_49 * 4
        points += stats.fg_50_59 * 5
        points += stats.fg_60_plus * 6

        # Defense
        points += stats.sacks * 1
        points += stats.interceptions_def * 2
        points += stats.fumbles_recovered * 2
        points += stats.safeties * 2
        points += stats.blocked_kicks * 2

        if stats.points_allowed is not None:
            points += self._get_points_allowed_score(stats.points_allowed)

        if stats.yards_allowed is not None:
            points += self._get_yards_allowed_score(stats.yards_allowed)

        # Returns
        points += stats.return_tds * 6
        points += stats.two_pt_return * 2
        points += stats.one_pt_safety * 1

        # General
        points += stats.fumbles_lost * -2

        return points

    def _get_points_allowed_score(self, points: int) -> float:
        if points == 0: return 5
        if 1 <= points <= 6: return 4
        if 7 <= points <= 13: return 3
        if 14 <= points <= 17: return 1
        if 28 <= points <= 34: return -1
        if 35 <= points <= 45: return -3
        if points >= 46: return -5
        return 0

    def _get_yards_allowed_score(self, yards: int) -> float:
        if yards < 100: return 5
        if 100 <= yards <= 199: return 3
        if 200 <= yards <= 299: return 2
        if 350 <= yards <= 399: return -1
        if 400 <= yards <= 449: return -3
        if 450 <= yards <= 499: return -5
        if 500 <= yards <= 549: return -6
        if yards >= 550: return -7
        return 0
