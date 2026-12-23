from dataclasses import dataclass
from enum import Enum
from typing import List, Dict
from src.fantasy.players.models import Player, Position

# Creating a synthetic pool of players for testing
# Format: (id, name, position, nfl_team)
PLAYER_DATA = [
    # QBs
    ("p1", "Patrick Mahomes", Position.QB, "KC"),
    ("p2", "Josh Allen", Position.QB, "BUF"),
    ("p3", "Lamar Jackson", Position.QB, "BAL"),
    ("p4", "Joe Burrow", Position.QB, "CIN"),
    ("p5", "C.J. Stroud", Position.QB, "HOU"),
    ("p6", "Jordan Love", Position.QB, "GB"),
    ("p7", "Brock Purdy", Position.QB, "SF"),
    ("p8", "Dak Prescott", Position.QB, "DAL"),
    ("p9", "Tua Tagovailoa", Position.QB, "MIA"),
    ("p10", "Justin Herbert", Position.QB, "LAC"),
    ("p11", "Trevor Lawrence", Position.QB, "SJA"),
    ("p12", "Geno Smith", Position.QB, "SEA"),
    ("p13", "Baker Mayfield", Position.QB, "TB"),
    ("p14", "Derek Carr", Position.QB, "NO"),
    ("p15", "Will Levis", Position.QB, "TEN"),

    # RBs
    ("p16", "Christian McCaffrey", Position.RB, "SF"),
    ("p17", "Breece Hall", Position.RB, "NYJ"),
    ("p18", "Bijan Robinson", Position.RB, "ATL"),
    ("p19", "Saquon Barkley", Position.RB, "PHI"),
    ("p20", "Jonathan Taylor", Position.RB, "IND"),
    ("p21", "Jahmyr Gibbs", Position.RB, "DET"),
    ("p22", "Kyren Williams", Position.RB, "LAR"),
    ("p23", "Travis Etienne", Position.RB, "JAX"),
    ("p24", "Derrick Henry", Position.RB, "BAL"),
    ("p25", "Isiah Pacheco", Position.RB, "KC"),
    ("p26", "James Cook", Position.RB, "BUF"),
    ("p27", "Rachaad White", Position.RB, "TB"),
    ("p28", "Joe Mixon", Position.RB, "HOU"),
    ("p29", "Alvin Kamara", Position.RB, "NO"),
    ("p30", "Kenneth Walker", Position.RB, "SEA"),
    ("p31", "David Montgomery", Position.RB, "DET"),
    ("p32", "Najee Harris", Position.RB, "PIT"),
    ("p33", "D'Andre Swift", Position.RB, "CHI"),
    ("p34", "James Conner", Position.RB, "ARI"),
    ("p35", "Rhamondre Stevenson", Position.RB, "NE"),
    ("p36", "Zamir White", Position.RB, "LV"),
    ("p37", "Raheem Mostert", Position.RB, "MIA"),
    ("p38", "Javonte Williams", Position.RB, "DEN"),
    ("p39", "Brian Robinson", Position.RB, "WAS"),
    ("p40", "Zack Moss", Position.RB, "CIN"),

    # WRs
    ("p41", "Justin Jefferson", Position.WR, "MIN"),
    ("p42", "CeeDee Lamb", Position.WR, "DAL"),
    ("p43", "Tyreek Hill", Position.WR, "MIA"),
    ("p44", "Ja'Marr Chase", Position.WR, "CIN"),
    ("p45", "Amon-Ra St. Brown", Position.WR, "DET"),
    ("p46", "A.J. Brown", Position.WR, "PHI"),
    ("p47", "Garrett Wilson", Position.WR, "NYJ"),
    ("p48", "Puka Nacua", Position.WR, "LAR"),
    ("p49", "Davante Adams", Position.WR, "LV"),
    ("p50", "Chris Olave", Position.WR, "NO"),
    ("p51", "Brandon Aiyuk", Position.WR, "SF"),
    ("p52", "Nico Collins", Position.WR, "HOU"),
    ("p53", "Drake London", Position.WR, "ATL"),
    ("p54", "Michael Pittman", Position.WR, "IND"),
    ("p55", "DeVonta Smith", Position.WR, "PHI"),
    ("p56", "Jaylen Waddle", Position.WR, "MIA"),
    ("p57", "Zay Flowers", Position.WR, "BAL"),
    ("p58", "Tee Higgins", Position.WR, "CIN"),
    ("p59", "George Pickens", Position.WR, "PIT"),
    ("p60", "Tank Dell", Position.WR, "HOU"),
    ("p61", "Amari Cooper", Position.WR, "CLE"),
    ("p62", "Terry McLaurin", Position.WR, "WAS"),
    ("p63", "Christian Kirk", Position.WR, "JAX"),
    ("p64", "Keenan Allen", Position.WR, "CHI"),
    ("p65", "Courtland Sutton", Position.WR, "DEN"),
    ("p66", "Rashee Rice", Position.WR, "KC"),
    ("p67", "Calvin Ridley", Position.WR, "TEN"),
    ("p68", "Rome Odunze", Position.WR, "CHI"),
    ("p69", "Ladd McConkey", Position.WR, "LAC"),
    ("p70", "Jaxon Smith-Njigba", Position.WR, "SEA"),

    # TEs
    ("p71", "Travis Kelce", Position.TE, "KC"),
    ("p72", "Sam LaPorta", Position.TE, "DET"),
    ("p73", "Mark Andrews", Position.TE, "BAL"),
    ("p74", "Trey McBride", Position.TE, "ARI"),
    ("p75", "George Kittle", Position.TE, "SF"),
    ("p76", "Dalton Kincaid", Position.TE, "BUF"),
    ("p77", "Kyle Pitts", Position.TE, "ATL"),
    ("p78", "Evan Engram", Position.TE, "JAX"),
    ("p79", "Jake Ferguson", Position.TE, "DAL"),
    ("p80", "David Njoku", Position.TE, "CLE"),
    ("p81", "T.J. Hockenson", Position.TE, "MIN"),
    ("p82", "Dalton Schultz", Position.TE, "HOU"),
    ("p83", "Dallas Goedert", Position.TE, "PHI"),
    ("p84", "Cole Kmet", Position.TE, "CHI"),
    ("p85", "Luke Musgrave", Position.TE, "GB"),

    # K
    ("p86", "Justin Tucker", Position.K, "BAL"),
    ("p87", "Harrison Butker", Position.K, "KC"),
    ("p88", "Younghoe Lee", Position.K, "DET"),
    ("p89", "Jake Elliott", Position.K, "PHI"),
    ("p90", "Cairo Santos", Position.K, "CHI"),
    ("p91", "Evan McPherson", Position.K, "CIN"),
    ("p92", "Cameron Forte", Position.K, "SFO"),
    ("p93", "Brandon Aubrey", Position.K, "DAL"),
    ("p94", "Jason Sanders", Position.K, "MIA"),
    ("p95", "Greg Zuercher", Position.K, "DEN"),
    ("p96", "Ka'imi Fairbairn", Position.K, "HOU"),
    ("p97", "Tyler Bass", Position.K, "BUF"),
    ("p98", "Dustin Gopsall", Position.K, "SJA"),
    ("p99", "Greg Zuercher", Position.K, "DEN"),
    ("p100", "Tyler Boyd", Position.K, "CIN"),

    # DST
    ("p101", "Ravens DST", Position.DST, "BAL"),
    ("p102", "49ers DST", Position.DST, "SF"),
    ("p103", "Browns DST", Position.DST, "CLE"),
    ("p104", "Cowboys DST", Position.DST, "DAL"),
    ("p105", "Jets DST", Position.DST, "NYJ"),
    ("p106", "Bills DST", Position.DST, "BUF"),
    ("p107", "Steelers DST", Position.DST, "PIT"),
    ("p108", "Chiefs DST", Position.DST, "KC"),
    ("p109", " Dolphins DST", Position.DST, "MIA"),
    ("p110", "Eagles DST", Position.DST, "PHI"),
    ("p111", "Texans DST", Position.DST, "HOU"),
    ("p112", "Saints DST", Position.DST, "NO"),
    ("p113", "Chargers DST", Position.DST, "LAC"),
    ("p114", "Seahawks DST", Position.DST, "SEA"),
    ("p115", "Colts DST", Position.DST, "IND"),
]

def get_synthetic_players() -> List[Player]:
    return [Player(id=d[0], name=d[1], position=d[2], nfl_team=d[3]) for d in PLAYER_DATA]

def get_synthetic_projections() -> Dict[str, float]:
    # Very naive projections for testing
    # In a real app, this would come from a data provider
    projections = {}
    for i, p in enumerate(PLAYER_DATA):
        player_id = p[0]
        pos = p[2]
        # Give higher values to earlier players in the list
        if pos == Position.QB:
            projections[player_id] = 400 - (i * 2)
        elif pos == Position.RB:
            projections[player_id] = 300 - (i * 2)
        elif pos == Position.WR:
            projections[player_id] = 280 - (i * 2)
        elif pos == Position.TE:
            projections[player_id] = 200 - (i * 2)
        elif pos == Position.K:
            projections[player_id] = 120 - (i * 2)
        elif pos == Position.DST:
            projections[player_id] = 110 - (i * 2)
        else:
            projections[player_id] = 100.0
    return projections
