# Self-contained CSP solver for tournament scheduling (no external libs)
from itertools import product

teams = ["T1", "T2", "T3", "T4"]
matches = [(t1, t2) for i, t1 in enumerate(teams) for t2 in teams[i+1:]]

time_slots = [1, 2, 3]
stadiums = ["A", "B"]

# Domain: all (time_slot, stadium) pairs
domain = [(t, s) for t, s in product(time_slots, stadiums)]

def no_same_team_same_slot(assignments, match, value):
    """Return False if this would cause a team to play two matches in the same slot."""
    tslot, stad = value
    team1, team2 = match
    for m, val in assignments.items():
        if val is None:
            continue
        assigned_slot, assigned_stad = val
        if (team1 in m or team2 in m) and (assigned_slot == tslot):
            return False
    return True

def no_same_stadium_slot(assignments, match, value):
    """Return False if some other match already uses the same (slot, stadium)."""
    tslot, stad = value
    for m, val in assignments.items():
        if val is None:
            continue
        if val[0] == tslot and val[1] == stad:
            return False
    return True

def backtrack(index, matches, assignments, domains, solutions, limit=None):
    """Standard recursive backtracking over matches."""
    if index >= len(matches):
        solutions.append(assignments.copy())
        return
    match = matches[index]
    for value in domains:
        if (no_same_team_same_slot(assignments, match, value) and
            no_same_stadium_slot(assignments, match, value)):
            assignments[match] = value
            backtrack(index+1, matches, assignments, domains, solutions, limit)
            assignments[match] = None
        if limit is not None and len(solutions) >= limit:
            return

# Run solver
initial_assignments = {m: None for m in matches}
solutions = []
backtrack(0, matches, initial_assignments, domain, solutions)

print("Total valid schedules found:", len(solutions))
if solutions:
    sample = solutions[0]
    for match, sched in sample.items():
        print(f"{match}: Time Slot {sched[0]}, Stadium {sched[1]}")
