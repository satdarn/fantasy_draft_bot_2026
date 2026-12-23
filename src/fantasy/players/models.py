from dataclasses import dataclass
from enum import Enum
from typing import Optional
from datetime import datetime

class Position(Enum):
    QB = "QB"
    RB = "RB"
    WR = "WR"
    TE = "TE"
    K = "K"
    DST = "D/ST"

@dataclass(frozen=True)
class Player:
    id: str
    name: str
    position: Position
    nfl_team: str
    depth_chart_role: str = "Unknown"

@dataclass(frozen=True)
class Projection:
    player_id: str
    projected_points: float
    generated_at: datetime
    data_cutoff: datetime
    model_version: str
    confidence: float = 1.0
