# Fantasy Football Optimization Platform — Development Context

## Mission

Build a software platform whose purpose is to maximize the probability that the user's fantasy football team wins their league.

This is not intended to be a generic fantasy football advice app. It should be a **league-specific decision-support and optimization engine** that models the user's exact scoring, roster, opponents, schedule, player projections, injuries, waivers, trades, and game uncertainty.

The guiding objective is:

> Given the current league state and available information, recommend the action that maximizes the user's probability of winning, while accounting for playoff probability, expected points, uncertainty, roster construction, and future value.

The system should favor transparent, testable models before introducing machine learning.

---

# 1. Target League

The initial target is an ESPN Fantasy Football league.

## League

- Name: Crossing Continental California
- Platform: ESPN Fantasy
- Teams: 12
- Scoring: Head-to-head points, PPR
- League manager: Yes
- Player universe: NFL
- Public: No

## Teams

1. Julian's Edelmans (JE) — Julian Rodriguez
2. Esau's Excellent Team (EET) — Esau Bonilla
3. Team 3 (TM3) — no manager
4. Electrical Substation (NRS) — Ryan Wang
5. Joe's Finest Team — **the user's team**
6. Team 6 (TM6) — no manager
7. Wilfredo's Wild Team (WWT) — Wilfredo Francisco
8. Austin's Awesome Team (AAT) — Austin Ichiuji
9. Team 9 (TM9) — no manager
10. the summer i turned purdy (SITP) — Ali Ocampo
11. Elijah's Team (Et) — Elijah Orosco
12. Bail Bonders (Bb) — Adrian Arellano

The user's team should be represented internally with a stable ID, e.g. `JFT`, rather than relying on display names.

---

# 2. Draft

- Date: August 15, 2026
- Time: 7:00 PM PDT
- Type: Snake
- Time per pick: 90 seconds
- Draft order: randomized one hour before draft
- No keepers

The draft is the first major development milestone because it provides a concrete deadline and a high-value optimization problem.

The system should eventually support a live draft assistant that ingests draft events and recalculates recommendations after every pick.

---

# 3. Roster Configuration

Roster size: 16

Starters: 9

Bench: 7

IR: 1

Starting lineup:

- QB: 1
- RB: 2
- WR: 2
- TE: 1
- FLEX: 1
- D/ST: 1
- K: 1

Maximum roster counts:

- QB: 4
- RB: 8
- WR: 8
- TE: 3
- D/ST: 3
- K: 3

The FLEX is a normal position-flex slot and should accept the league's eligible offensive positions according to ESPN's actual rules.

---

# 4. Scoring

## Passing

- Passing yards: 0.04 points / yard
- Passing TD: 4
- Interception thrown: -2
- Passing 2-point conversion: +2

## Rushing

- Rushing yards: 0.1 points / yard
- Rushing TD: 6
- Rushing 2-point conversion: +2

## Receiving

- Receiving yards: 0.1 points / yard
- Reception: +1
- Receiving TD: 6
- Receiving 2-point conversion: +2

This is PPR.

## Kicking

- PAT made: +1
- FG miss: -1
- FG 0–39 yards: +3
- FG 40–49 yards: +4
- FG 50–59 yards: +5
- FG 60+ yards: +6

## Defensive scoring

- Sack: +1
- Interception: +2
- Fumble recovered: +2
- Safety: +2
- 0 points allowed: +5
- 1–6 points allowed: +4
- 7–13 points allowed: +3
- 14–17 points allowed: +1
- 28–34 points allowed: -1
- 35–45 points allowed: -3
- 46+ points allowed: -5
- <100 total yards allowed: +5
- 100–199 total yards allowed: +3
- 200–299 total yards allowed: +2
- 350–399 total yards allowed: -1
- 400–449 total yards allowed: -3
- 450–499 total yards allowed: -5
- 500–549 total yards allowed: -6
- 550+ total yards allowed: -7
- Blocked punt/PAT/FG: +2

Return TDs:

- Kickoff return TD: +6
- Punt return TD: +6
- Interception return TD: +6
- Fumble return TD: +6
- Blocked punt/FG return TD: +6
- Fumble recovered for TD: +6
- 2-point return: +2
- 1-point safety: +1

Fumbles:

- Fumble lost: -2

Some defensive scoring entries were repeated in the ESPN display. Treat them as a single scoring rule, not duplicated points.

---

# 5. League / Transaction Rules

## Regular season

- Starts NFL Week 1
- 14 regular-season matchups
- One week per matchup
- No home-field advantage
- No bonus wins/losses
- Matchup ties have no tiebreaker

## Playoffs

- 7 playoff teams
- Round 1: 1 week
- Round 2: 1 week
- Championship: 1 week
- Playoff seeding tiebreaker: total points for
- No playoff reseeding
- Consolation ladder enabled
- Teams not eligible for 7th place are locked from transactions

Important strategic implication:

**7 of 12 teams make the playoffs (~58%).**

The optimization objective should therefore evolve through the season. Early season should emphasize maintaining a high probability of reaching the playoffs while retaining championship upside. Later season should increasingly optimize championship probability.

## Waivers

- Player acquisition system: Waivers
- Waiver period: 1 day
- Waiver order: inverse order of standings
- Waiver order resets each week
- No season acquisition limit
- No FAAB
- Lineup changes lock individually at scheduled game time
- Lineup protection is ON
- ESPN's undroppable player list is enabled

The weekly reset of inverse standings makes waiver priority a short-term resource rather than a persistent asset. This should be modeled explicitly.

The 1-day waiver period makes injury/news detection particularly valuable.

## Trades

- No trade limit
- Trade deadline: December 2, 2026 at 9:00 AM PST
- Review period: 1 day
- 6 votes required to veto
- No keepers

---

# 6. Core Product Philosophy

Do not build a static rankings website.

Build a **decision engine**.

Every recommendation should conceptually answer:

> "Given the current league state, what action produces the best expected outcome for this team?"

Potential actions:

- Start player A
- Bench player B
- Claim player C
- Do not use waiver priority
- Drop player D
- Trade player E for player F
- Target another team's player
- Hold
- Stream D/ST
- Stream K
- Draft player X

The system should be able to evaluate "do nothing" as a valid action.

A good assistant should not manufacture moves.

---

# 7. Primary Objective Function

Do NOT initially optimize solely for projected fantasy points.

The highest-level objective should eventually be:

**maximize championship probability.**

Secondary metrics:

1. Playoff probability
2. Probability of top-4 seed
3. Weekly win probability
4. Expected points for
5. Roster value
6. Future roster value
7. Risk / variance

For a weekly matchup:

`maximize P(user_score > opponent_score)`

For a season:

`maximize P(user_wins_championship)`

Because scoring distributions are stochastic, these should be estimated through simulation.

---

# 8. Player Model

Avoid a player model containing only a single projected point value.

A player should have a projected distribution.

Conceptually:

```text
Player
├── identity
├── position
├── team
├── depth_chart_role
├── historical_usage
├── recent_usage
├── projected_usage
├── injury_status
├── matchup
├── game_environment
├── projected_stats
│   ├── mean
│   ├── variance
│   ├── floor
│   └── ceiling
└── confidence
```

The projection system should ultimately estimate distributions for underlying football statistics, then transform those into fantasy points according to league scoring.

For example:

```text
targets
receptions
receiving yards
rush attempts
rushing yards
TD probability
```

are preferable to directly predicting only fantasy points.

---

# 9. Replacement Value

Player value must be league-specific.

Do not hard-code global rankings.

Use:

`value = projected fantasy production - replacement-level production`

Replacement level depends on:

- 12 teams
- starting roster requirements
- FLEX
- bench size
- positional scarcity
- currently available players
- draft state
- waiver availability

Positional scarcity must be recalculated dynamically.

---

# 10. Monte Carlo Simulation

The system should use simulation rather than relying exclusively on point estimates.

Potential approach:

1. Estimate player statistical distributions.
2. Sample player outcomes.
3. Convert sampled stats into fantasy points.
4. Construct team scores.
5. Compare teams.
6. Repeat thousands of times.

Example:

```python
for simulation in range(N):
    player_outcomes = sample_player_distributions()
    fantasy_scores = apply_scoring(player_outcomes)
    user_score = evaluate_lineup(user_lineup, fantasy_scores)
    opponent_score = evaluate_lineup(opponent_lineup, fantasy_scores)

    if user_score > opponent_score:
        wins += 1
```

Start with a transparent Monte Carlo implementation. Optimize later.

---

# 11. Correlation Matters

Do not assume all player outcomes are independent forever.

Important correlations include:

- QB ↔ WR
- QB ↔ TE
- QB ↔ opposing pass catchers
- RB ↔ team offensive environment
- WR/TE ↔ game pace
- D/ST ↔ opposing offense
- kicker ↔ offensive scoring opportunities
- players on the same team

A future version should model these correlations so simulation does not produce unrealistic outcomes.

---

# 12. Draft Optimizer

The draft engine is the first major feature.

After every pick:

1. Remove drafted player.
2. Update league rosters.
3. Recalculate positional scarcity.
4. Recalculate replacement levels.
5. Evaluate roster construction.
6. Evaluate remaining draft paths.
7. Recommend the best available players.

Do not simply rank remaining players.

The draft optimizer should consider:

- projected production
- replacement value
- positional scarcity
- roster needs
- future availability
- positional depth
- player uncertainty
- upside
- roster construction
- expected value of future picks

Late-round drafting should increasingly emphasize upside and optionality.

---

# 13. Draft Simulation

Before the draft, simulate thousands of plausible drafts.

Inputs:

- ADP / market behavior
- league size
- draft position
- snake order
- positional tendencies
- available players
- user strategy
- opponent tendencies, if inferable

Outputs:

- expected roster quality
- projected points
- positional composition
- probability of finding specific players
- strategy comparisons

Potential analysis:

```text
Strategy                 Championship %
Balanced                 ...
RB-heavy                 ...
WR-heavy                 ...
Early QB                 ...
Late QB                  ...
Elite TE                 ...
```

Do not assume these values. Calculate them for this league.

---

# 14. Live Draft Assistant

Eventually the program should support a live draft mode.

Input:

```text
draft event
```

Pipeline:

```text
draft event
    ↓
update league state
    ↓
remove player
    ↓
recompute scarcity
    ↓
evaluate candidates
    ↓
recommend pick
```

Desired output:

```text
JFT — PICK 52

Recommended:
Player X

Value: ...
Replacement advantage: ...
Roster fit: ...
Availability probability: ...

Alternatives:
Player Y
Player Z
Player W
```

The recommendation should explain WHY.

---

# 15. Weekly Lineup Optimizer

Given the user's roster and weekly projections:

1. Generate every legal lineup, or use integer optimization.
2. Evaluate expected score.
3. Evaluate score distribution.
4. Evaluate win probability against the current opponent.
5. Recommend lineup.

Initially, brute-force all legal lineups is acceptable because roster size is small.

Later, use integer programming if necessary.

Important:

**Optimize against the opponent, not merely for maximum expected points.**

Example:

```text
Lineup A
Expected score: 126
Win probability: 44%

Lineup B
Expected score: 123
Win probability: 52%
```

Against a specific opponent, B can be the correct decision.

---

# 16. Risk-Aware Lineup Strategy

The optimizer should understand game-state strategy.

If heavily favored:

- prefer higher-floor players

If a significant underdog:

- potentially prefer higher-variance players

If projections are close:

- expected value may dominate

The exact risk policy should be learned/tested empirically rather than hard-coded permanently.

---

# 17. Waiver Optimizer

For every available player, calculate:

- current projected value
- probability of becoming a starter
- expected role change
- injury-related opportunity
- schedule
- future value
- roster fit
- replacement level
- probability another team claims them
- value of using waiver priority

Because waiver priority resets each week, model the opportunity cost only within the current waiver cycle.

Potential recommendation:

```text
CLAIM
Player X

Expected immediate gain: +...
Starter probability: ...
Future value: ...
Priority cost: ...
```

Also support:

```text
DO NOT CLAIM
```

when the opportunity cost is not justified.

---

# 18. News / Injury Event Pipeline

News should be treated as state-changing events.

Example:

```text
RB1 OUT
    ↓
backup role probability ↑
    ↓
backup projection ↑
    ↓
offensive distribution changes
    ↓
QB/WR/TE projections potentially change
    ↓
waiver recommendations change
```

Represent events explicitly:

```python
Event(
    type=PLAYER_STATUS_CHANGE,
    player_id=...,
    timestamp=...,
    confidence=...
)
```

News ingestion should eventually distinguish:

- rumor
- probable
- questionable
- doubtful
- confirmed out
- confirmed active

The system should preserve timestamps so predictions can be evaluated against information that was actually available at decision time.

---

# 19. Trade Analyzer

Evaluate trades by simulating the user's team before and after.

Do not only assign a generic trade grade.

Calculate:

```text
Before:
Playoff probability = X
Championship probability = Y

After:
Playoff probability = A
Championship probability = B
```

Also consider:

- positional replacement level
- schedule
- injury risk
- playoff schedule
- roster fit
- depth
- future upside
- uncertainty

A trade is good if it improves the team's actual objective, even if the generic player ranking says otherwise.

---

# 20. Team-Specific Trade Targeting

The system should identify trade targets by analyzing other teams.

For each opposing roster:

```text
Their excess:
    WR depth
    RB shortage

Our excess:
    RB depth
    WR shortage

Potential exchange:
    our RB3 → their WR2
```

The system should search the space of plausible trades and rank them by change in championship probability.

It should also account for whether the other manager is likely to accept, if enough historical behavior is available.

---

# 21. D/ST and Kicker

Treat these as streaming positions.

D/ST model inputs:

- opponent offensive efficiency
- sack opportunity
- turnover opportunity
- expected scoring
- expected points allowed
- game environment
- weather
- offensive line matchup

Kicker model inputs:

- offensive efficiency
- red-zone efficiency
- field-goal opportunities
- expected scoring
- weather
- game environment

Avoid spending significant draft capital on these positions unless league-specific evidence says otherwise.

---

# 22. Full Season Simulation

Eventually simulate entire seasons.

A season simulation should include:

- player outcomes
- weekly team scores
- injuries / availability
- lineups
- waiver actions
- trades
- schedules
- standings
- playoff qualification
- playoff matchups
- championship

Output:

```text
Playoff probability
Top-4 probability
#1 seed probability
Championship probability
```

This should be the foundation of the highest-level optimizer.

---

# 23. League State Architecture

Represent the current league as a state.

Conceptual model:

```text
LeagueState
├── rules
├── current_week
├── teams[]
│   ├── roster[]
│   ├── record
│   ├── points_for
│   └── schedule
├── players[]
├── games[]
├── injuries[]
├── transactions[]
└── draft_state
```

Actions operate on state:

```text
state
  ↓
candidate action
  ↓
simulate future
  ↓
evaluate outcome
```

Candidate actions can include:

```text
start X
bench Y
claim X
drop Y
trade X for Y
do nothing
```

This is a useful abstraction for the entire platform.

---

# 24. Recommended Initial Architecture

Start in Python because the project benefits from:

- NumPy
- pandas
- SciPy
- scikit-learn
- OR-Tools or scipy.optimize
- strong data tooling

Suggested structure:

```text
fantasy/
├── pyproject.toml
├── README.md
├── context.md
├── src/
│   └── fantasy/
│       ├── league/
│       │   ├── models.py
│       │   ├── scoring.py
│       │   ├── roster.py
│       │   └── rules.py
│       │
│       ├── players/
│       │   ├── models.py
│       │   ├── stats.py
│       │   └── projections.py
│       │
│       ├── data/
│       │   ├── nfl.py
│       │   ├── espn.py
│       │   ├── injuries.py
│       │   └── news.py
│       │
│       ├── simulation/
│       │   ├── player.py
│       │   ├── lineup.py
│       │   ├── matchup.py
│       │   ├── season.py
│       │   └── draft.py
│       │
│       ├── optimize/
│       │   ├── lineup.py
│       │   ├── draft.py
│       │   ├── waiver.py
│       │   └── trade.py
│       │
│       ├── evaluation/
│       │   ├── calibration.py
│       │   ├── predictions.py
│       │   └── decisions.py
│       │
│       └── cli/
│           └── main.py
│
└── tests/
    ├── test_scoring.py
    ├── test_roster.py
    ├── test_lineup.py
    └── test_simulation.py
```

The exact structure can change if implementation experience suggests a better design.

---

# 25. Data Model Principles

Prefer normalized, stable IDs over display names.

Do not use strings such as `"Joe's Finest Team"` as primary identifiers.

Use IDs for:

- league
- team
- player
- game
- transaction
- event

Display names should be metadata.

Preserve historical state.

A prediction must be reproducible using the information that was available when the prediction was made.

This is important for evaluating whether the system is actually improving.

---

# 26. Data Provenance

Every projection should eventually have provenance.

Conceptually:

```text
Projection
├── player_id
├── generated_at
├── data_cutoff
├── model_version
├── inputs
├── mean
├── variance
└── confidence
```

This allows backtesting and prevents accidental use of future information.

Avoid "data leakage."

---

# 27. Model Development Philosophy

Do not start with a giant ML model.

Start with:

1. deterministic league/scoring model
2. historical statistical projections
3. transparent probability distributions
4. Monte Carlo simulation
5. optimization
6. backtesting
7. calibration
8. only then ML where it demonstrably helps

Every model should be evaluated against a baseline.

Examples:

- ESPN projections
- consensus projections
- simple rolling-average model
- ADP
- naive positional rankings

The goal is not to make a clever model.

The goal is to make **better decisions**.

---

# 28. Evaluation Framework

Track two different classes of performance.

## Prediction performance

- MAE
- RMSE
- bias
- calibration
- probabilistic calibration
- floor/ceiling accuracy

## Decision performance

This is more important.

Measure:

- lineup decision value
- waiver decision value
- trade decision value
- draft value
- win probability improvement
- points-for improvement
- playoff probability improvement
- championship probability improvement

A model can have worse raw point prediction accuracy but make better decisions.

---

# 29. Backtesting

The system should eventually support historical backtesting.

For a historical week:

1. Freeze the information available before the relevant deadline.
2. Generate projections.
3. Generate recommendations.
4. Compare against actual outcomes.
5. Calculate decision value.

Never allow future information to leak into the prediction.

This is essential if ML is introduced.

---

# 30. User Interface

Initial interface should be CLI-first.

Example:

```bash
fantasy league status
fantasy draft recommend
fantasy draft simulate
fantasy lineup optimize
fantasy waivers analyze
fantasy trade analyze
fantasy season simulate
```

A later web UI can expose the same engine.

Potential dashboard:

```text
JFT
──────────────────────────

Championship     17.9%
Playoffs         82.7%
Projected PF     127.8

THIS WEEK

Start:
  ...

Bench:
  ...

Waivers:
  ...

Trade Targets:
  ...

Edges:
  ...
```

The engine should remain independent of the UI.

---

# 31. Important Strategic Principle

Do not optimize for "being right about football."

Optimize for:

**making profitable fantasy decisions.**

Examples:

A player projection can be slightly wrong but still produce the correct start decision.

A player projection can be very accurate but still produce the wrong start decision if it ignores the opponent and variance.

The ultimate test is:

> Did the recommendation improve the user's probability of winning?

---

# 32. First MVP

Do NOT implement everything immediately.

The first MVP should contain exactly:

### A. League model

- scoring rules
- roster constraints
- team definitions
- draft configuration

### B. Player database

- player identity
- team
- position
- historical stats
- basic projections

### C. Replacement-value engine

- positional replacement levels
- league-specific player values

### D. Draft simulator

- snake draft
- opponent picks
- user picks
- positional scarcity
- roster construction

### E. Draft recommender

Input:

```text
current draft state
```

Output:

```text
best player
alternatives
reason
```

This is enough to make the first useful version.

---

# 33. Second Phase

After the draft:

- weekly projections
- lineup optimizer
- Monte Carlo matchup simulation
- waiver recommendations
- D/ST streaming
- kicker streaming

---

# 34. Third Phase

Then:

- trade optimizer
- full-season simulation
- playoff simulation
- news/injury event system
- team-specific trade targeting

---

# 35. Fourth Phase

Finally:

- automated data ingestion
- historical backtesting
- model calibration
- ML experiments
- live ESPN integration
- web dashboard
- notifications

---

# 36. Development Priorities

Prioritize in this order:

1. Correct league modeling
2. Correct scoring
3. Correct roster legality
4. Correct player data
5. Correct replacement value
6. Correct draft simulation
7. Correct lineup optimization
8. Probabilistic simulation
9. Waiver optimization
10. Trade optimization
11. Full-season simulation
12. ML / advanced modeling
13. UI polish

Correctness is more important than sophistication.

---

# 37. Important Engineering Constraints

The system must be:

- deterministic when given a fixed random seed
- testable
- modular
- reproducible
- data-source agnostic where practical
- explicit about uncertainty
- explicit about model versions
- resistant to future-data leakage

Do not tightly couple:

- ESPN API/data acquisition
- player projections
- league rules
- simulation
- optimization
- UI

They should communicate through clean internal models.

---

# 38. Immediate Task for the Development Agent

Start by implementing the **domain model**, not scraping and not ML.

Recommended sequence:

1. Create the Python project.
2. Define `League`, `Team`, `Player`, `Roster`, `ScoringRules`, `DraftState`.
3. Implement the exact league scoring rules.
4. Implement roster legality validation.
5. Implement fantasy-point calculation from raw player statistics.
6. Implement positional replacement-value calculation.
7. Add unit tests for all scoring rules.
8. Create a small synthetic player dataset.
9. Implement a basic snake-draft simulator.
10. Implement a basic draft recommendation engine.
11. Only after that begin integrating real NFL/ESPN data.

Do not make external API assumptions before inspecting the available data sources and their licensing/access constraints.

---

# 39. Design Question to Keep in Mind

The long-term architecture should allow the following transformation:

```text
                ┌───────────────────┐
                │   Current State   │
                └─────────┬─────────┘
                          │
                    Candidate Actions
                          │
             ┌────────────┼────────────┐
             ▼            ▼            ▼
          Lineup       Waiver        Trade
             │            │            │
             └────────────┼────────────┘
                          ▼
                    Future Simulation
                          │
                          ▼
                   Outcome Distribution
                          │
                          ▼
                 Decision Evaluation
                          │
                          ▼
                   Recommended Action
```

That abstraction should be considered the core of the platform.

---

# 40. Success Criteria

The platform is successful if, over time, it can demonstrate:

1. Better-calibrated player projections than its baseline.
2. Better lineup decisions than simple projected-point maximization.
3. Better waiver decisions than simple rankings.
4. Better trade decisions than generic player-value comparisons.
5. Better draft rosters than naive ADP drafting.
6. Ultimately, higher simulated and observed championship probability.

The final product should feel less like a fantasy rankings website and more like a **personal quantitative sports analyst that continuously evaluates the state of the league and recommends the highest-value action.**
