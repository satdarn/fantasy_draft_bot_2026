import sys
from src.fantasy.players.models import Player
from src.fantasy.league.models import Team, League, DraftConfig, DraftState, Roster
from src.fantasy.data.synthetic import get_synthetic_players, get_synthetic_projections
from src.fantasy.optimize.draft import DraftOptimizer

def main():
    print("--- Fantasy Football Draft Assistant ---")

    # 1. Setup Data
    players = get_synthetic_players()
    projections = get_synthetic_projections()

    # 2. Setup League
    config = DraftConfig(total_teams=12)

    # Create 12 teams
    teams = []
    for i in range(config.total_teams):
        teams.append(Team(id=f"T{i+1}", manager=f"Manager {i+1}"))

    # Define a draft order
    draft_order = [t.id for t in teams]

    state = DraftState(
        config=config,
        teams=teams,
        available_players=set(players),
        draft_order=draft_order
    )

    optimizer = DraftOptimizer(league_size=config.total_teams)

    # 3. Draft Loop
    while state.available_players and state.current_pick <= config.total_teams * config.roster_size:
        current_team_id = state.get_current_team_id()
        current_team = next(t for t in state.teams if t.id == current_team_id)

        print(f"\nPick {state.current_pick}: {current_team_id} ({current_team.manager})")

        # Get recommendation
        best_player, reason = optimizer.recommend_pick(state, projections)

        if best_player:
            print(f"Recommended: {best_player.name} ({best_player.position.value})")
            print(f"Reason: {reason}")

            # For the CLI demo, we'll just automatically pick the recommended player
            # in a real app, the user would input a player ID
            state.record_pick(best_player)
            print(f"Drafted {best_player.name}!")
        else:
            print("No recommendation available.")
            break

        if state.current_pick > 10: # Limit demo to 10 picks
            print("\nDemo limit reached. Ending draft simulation.")
            break

if __name__ == "__main__":
    main()
