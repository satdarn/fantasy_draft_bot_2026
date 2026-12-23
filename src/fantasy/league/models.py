from dataclasses import dataclass, field
from typing import List, Dict, Set
from src.fantasy.league.roster import Roster
from src.fantasy.players.models import Player

@dataclass
class Team:
    id: str
    manager: str
    roster: Roster = field(default_factory=Roster)

@dataclass
class DraftConfig:
    total_teams: int = 12
    roster_size: int = 16
    is_snake: bool = True

@dataclass
class DraftState:
    config: DraftConfig
    teams: List[Team]
    available_players: Set[Player]
    current_pick: int = 1
    draft_order: List[str] = field(default_factory=list) # List of team IDs

    def get_current_team_id(self) -> str:
        # For snake draft, the order reverses every round
        round_num = (self.current_pick - 1) // self.config.total_teams
        pick_in_round = (self.current_pick - 1) % self.config.total_teams

        if self.config.is_snake and round_num % 2 == 1:
            # Reverse order for even rounds (0-indexed round_num % 2 == 1 means round 2, 4...)
            return self.draft_order[self.config.total_teams - 1 - pick_in_round]
        else:
            return self.draft_order[pick_in_round]

    def record_pick(self, player: Player):
        team_id = self.get_current_team_id()
        team = next(t for t in self.teams if t.id == team_id)
        team.roster.add_player(player)
        self.available_players.remove(player)
        self.current_pick += 1

@dataclass
class League:
    name: str
    teams: List[Team]
    config: DraftConfig
    # scoring_rules will be handled in scoring.py
