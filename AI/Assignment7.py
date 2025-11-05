# Goal Stack Planner (corrected & runnable)
# Adapted from the lab manual (Block World / Goal Stack Planning)

class GoalStackPlanner:
    def __init__(self, initial, goal, actions):
        # current world state (set for fast membership checks)
        self.state = set(initial)
        # stack initialized with goal facts (list used as LIFO stack)
        self.stack = list(goal)[:]  # copy to avoid mutating original
        self.actions = actions
        self.plan = []

    def is_satisfied(self, fact):
        return fact in self.state

    def apply_action(self, action):
        # apply deletes then adds (STRIPS semantics)
        for d in action["delete"]:
            self.state.discard(d)
        for a in action["add"]:
            self.state.add(a)

    def find_action_for(self, goal_fact):
        # return first action that can add the requested fact
        for action in self.actions:
            if goal_fact in action["add"]:
                return action
        return None

    def plan_steps(self):
        # main GSP loop
        while self.stack:
            top = self.stack.pop()

            if isinstance(top, str):  # top is a goal fact (string)
                if not self.is_satisfied(top):
                    # find an action that achieves this fact
                    action = self.find_action_for(top)
                    if action is None:
                        raise Exception(f"No action can achieve goal: {top}")
                    # push the action and its preconditions (preconditions should be
                    # resolved before the action, so they are pushed AFTER action and
                    # therefore on top of it)
                    self.stack.append(action)
                    # push preconditions in order (they will be popped/processed first)
                    for pre in action["preconditions"]:
                        self.stack.append(pre)
                # if already satisfied, do nothing
            else:  # top is an action (dictionary)
                # if all preconditions are satisfied, apply the action
                if all(pre in self.state for pre in top["preconditions"]):
                    self.apply_action(top)
                    self.plan.append(top["name"])
                else:
                    # push action back, and push unsatisfied preconditions
                    # (so we try to satisfy them first)
                    self.stack.append(top)
                    for pre in top["preconditions"]:
                        if pre not in self.state:
                            self.stack.append(pre)
        return self.plan


# ---- STRIPS operator factory functions ----
def pickup(x):
    return {
        "name": f"PickUp({x})",
        "preconditions": [f"OnTable({x})", f"Clear({x})", "ArmEmpty"],
        "add": [f"Holding({x})"],
        "delete": [f"OnTable({x})", "ArmEmpty"]
    }

def putdown(x):
    return {
        "name": f"PutDown({x})",
        "preconditions": [f"Holding({x})"],
        "add": [f"OnTable({x})", f"Clear({x})", "ArmEmpty"],
        "delete": [f"Holding({x})"]
    }

def stack(x, y):
    return {
        "name": f"Stack({x},{y})",
        "preconditions": [f"Holding({x})", f"Clear({y})"],
        "add": [f"On({x},{y})", f"Clear({x})", "ArmEmpty"],
        "delete": [f"Holding({x})", f"Clear({y})"]
    }

def unstack(x, y):
    return {
        "name": f"UnStack({x},{y})",
        "preconditions": [f"On({x},{y})", f"Clear({x})", "ArmEmpty"],
        "add": [f"Holding({x})", f"Clear({y})"],
        "delete": [f"On({x},{y})", "ArmEmpty"]
    }


# ---- Initial state and goal (from your lab) ----
initial = [
    "OnTable(A)", "OnTable(B)", "OnTable(C)",
    "Clear(A)", "Clear(B)", "Clear(C)", "ArmEmpty"
]

goal = ["On(C,B)", "On(B,A)"]

# all actions available to the planner
actions = [
    pickup("A"), pickup("B"), pickup("C"),
    putdown("A"), putdown("B"), putdown("C"),
    stack("A","B"), stack("A","C"),
    stack("B","A"), stack("B","C"),
    stack("C","A"), stack("C","B"),
    unstack("A","B"), unstack("B","A"),
    unstack("C","A"), unstack("C","B")
]

# run planner
if __name__ == "__main__":
    planner = GoalStackPlanner(initial, goal, actions)
    solution = planner.plan_steps()
    print("Plan:", solution)
