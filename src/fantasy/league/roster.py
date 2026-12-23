from dataclasses import dataclass, field
from typing import Set, Dict
from src.fantasy.players.models import Player, Position

@dataclass
class Roster:
    players: Set[Player] = field(default_factory=set)

    MAX_POSITION_COUNTS = {
        Position.QB: 4,
        Position.RB: 8,
        Position.WR: 8,
        Position.TE: 3,
        Position.DST: 3,
        Position.K: 3,
    }

    MAX_TOTAL_SIZE = 16

    def add_player(self, player: Player):
        if len(self.players) >= self.MAX_TOTAL_SIZE:
            raise ValueError(f"Roster is full ({self.MAX_TOTAL_SIZE} players)")

        pos_count = sum(1 for p in self.players if p.position == player.position)
        if pos_count >= self.MAX_POSITION_COUNTS.get(player.position, 0):
            raise ValueError(f"Maximum players for position {player.position.value} reached")

        self.players.add(player)

    def remove_player(self, player: Player):
        if player in self.players:
            self.players.remove(player)

    def __contains__(self, player: Player) -> bool:
        return player in self.players

    def get_players_by_position(self, position: Position):
        return [p for p in self.players if p.position == position]

    def validate_lineup(self, lineup: Dict[str, Player]) -> bool:
        """
        Validates if the provided lineup is legal.
        lineup expected as: {'QB': player, 'RB1': player, 'RB2': player, ...}
        """
        # This will be expanded when we implement the lineup optimizer
        return True
