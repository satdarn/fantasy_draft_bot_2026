from typing import List, Dict, Tuple, Optional
from src.fantasy.players.models import Player, Position, Projection
from src.fantasy.league.models import DraftState, Team

class DraftOptimizer:
    def __init__(self, league_size: int = 12):
        self.league_size = league_size
        # Standard starting requirements per team
        self.requirements = {
            Position.QB: 1,
            Position.RB: 2,
            Position.WR: 2,
            Position.TE: 1,
            Position.K: 1,
            Position.DST: 1,
            "FLEX": 1,
        }

    def calculate_replacement_levels(self, available_players: List[Player], projections: Dict[str, float]) -> Dict[str, float]:
        """
        Calculates the replacement level (projected points) for each position.
        Replacement level is the points of the N-th best available player for that position,
        where N is the total number of starters across the league.
        """
        replacement_levels = {}

        # Group available players by position and sort by projections
        pos_groups: Dict[Position, List[float]] = {pos: [] for pos in Position}
        for p in available_players:
            proj = projections.get(p.id, 0.0)
            pos_groups[p.position].append(proj)

        for pos in pos_groups:
            pos_groups[pos].sort(reverse=True)

        # Standard positions
        for pos in [Position.QB, Position.RB, Position.WR, Position.TE, Position.K, Position.DST]:
            num_starters = self.requirements[pos] * self.league_size
            # If there are fewer players available than required starters, the replacement is the worst one or 0
            level = pos_groups[pos][num_starters - 1] if len(pos_groups[pos]) >= num_starters else (pos_groups[pos][-1] if pos_groups[pos] else 0.0)
            replacement_levels[pos.value] = level

        # FLEX: Simple approach - use the minimum of RB, WR, TE replacement levels
        # or calculate based on the remaining slots.
        flex_pos = [Position.RB, Position.WR, Position.TE]
        flex_pool = []
        for pos in flex_pos:
            flex_pool.extend(pos_groups[pos])
        flex_pool.sort(reverse=True)

        flex_num_starters = self.requirements["FLEX"] * self.league_size
        # This is a simplification. In reality, the FLEX replacement level depends on who is already taken as primary RB/WR/TEs.
        # We use the overall pool of RB/WR/TEs and take the one at (sum of starters + flex_starters)
        total_flex_pool_starters = (self.requirements[Position.RB] + self.requirements[Position.WR] + self.requirements[Position.TE]) * self.league_size + flex_num_starters

        flex_level = flex_pool[total_flex_pool_starters - 1] if len(flex_pool) >= total_flex_pool_starters else (flex_pool[-1] if flex_pool else 0.0)
        replacement_levels["FLEX"] = flex_level

        return replacement_levels

    def calculate_player_value(self, player: Player, projections: Dict[str, float], replacement_levels: Dict[str, float]) -> float:
        proj_points = projections.get(player.id, 0.0)

        # Value = Projected Points - Replacement Level
        # For RB/WR/TE, they can also be FLEX, so we take the better of their primary or FLEX replacement level
        pos_val = player.position.value
        if player.position in [Position.RB, Position.WR, Position.TE]:
            rep_level = min(replacement_levels[pos_val], replacement_levels["FLEX"])
        else:
            rep_level = replacement_levels.get(pos_val, 0.0)

        return proj_points - rep_level

    def recommend_pick(self, state: DraftState, projections: Dict[str, float]) -> Tuple[Optional[Player], str]:
        """
        Recommends the best player to draft given the current state.
        """
        available = list(state.available_players)
        if not available:
            return None, "No players available"

        rep_levels = self.calculate_replacement_levels(available, projections)

        user_team_id = state.get_current_team_id()
        user_team = next(t for t in state.teams if t.id == user_team_id)

        best_player = None
        best_value = -float('inf')
        reason = ""

        for player in available:
            val = self.calculate_player_value(player, projections, rep_levels)

            # Roster need multiplier: increase value if the user doesn't have a starter at this position yet
            multiplier = 1.0
            pos_players = user_team.roster.get_players_by_position(player.position)

            # If they haven't filled the minimum starters for this position
            if len(pos_players) < self.requirements.get(player.position, 1):
                multiplier = 1.2

            effective_value = val * multiplier

            if effective_value > best_value:
                best_value = effective_value
                best_player = player
                reason = f"High replacement value ({val:.2f}) and strong roster fit (multiplier {multiplier}x)."

        return best_player, reason
