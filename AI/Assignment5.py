"""
Interactive Expert System for Troubleshooting using Forward Chaining
Corrected and simplified version based on the lab PDF.
"""

# Knowledge base: rules as (premises_list, conclusion)
rules = [
    (["power_light_off"], "check_power_supply"),
    (["computer_not_starting", "power_supply_ok"], "check_RAM"),
    (["blank_display", "power_supply_ok"], "check_monitor_cable"),
    (["computer_not_starting", "blank_display"], "check_graphics_card"),
    (["strange_beep"], "check_motherboard"),
    (["computer_not_starting", "strange_beep"], "check_hard_disk"),
    (["computer_not_starting", "RAM_ok"], "check_operating_system"),
]

def forward_chaining(initial_facts, rules):
    """
    Forward chaining implementation that:
    - initial_facts: iterable of fact strings (e.g., "computer_not_starting")
    - rules: list of (premises_list, conclusion) where premises_list is list of fact strings
    Returns a set of all inferred facts (including initial ones).
    """
    inferred = set(initial_facts)  # current known facts
    applied = set()  # keep track of rules already applied to avoid re-applying identical conclusions
    changed = True

    while changed:
        changed = False
        for i, (premises, conclusion) in enumerate(rules):
            # if all premises are known and the conclusion is not already known
            if all(p in inferred for p in premises) and conclusion not in inferred:
                # add the conclusion
                inferred.add(conclusion)
                applied.add(i)
                changed = True
    return inferred

def print_solutions(facts):
    """Print only facts that look like solutions (we use 'check_' prefix in the rules)."""
    solutions = [f for f in facts if f.startswith("check_")]
    if solutions:
        print("\nSuggested Actions / Solutions:")
        for s in sorted(solutions):
            print(" -", s.replace("_", " "))
    else:
        print("\nNo solution found. Please provide more symptoms or refine inputs.")

def main():
    print("Troubleshooting Expert System (Forward Chaining)")
    print("Enter observed problems (symptoms).")
    print("Common options: computer_not_starting, power_light_off, blank_display, strange_beep")
    print("You may also enter facts discovered by inspection, e.g., power_supply_ok, RAM_ok")
    print("Type 'done' when finished.\n")

    user_facts = []
    while True:
        symptom = input("Enter a problem (or 'done'): ").strip()
        if symptom.lower() == "done":
            break
        if symptom == "":
            continue
        # accept any non-empty token as a fact (keeps system flexible)
        user_facts.append(symptom)

    inferred = forward_chaining(user_facts, rules)
    print("\nAll inferred facts (including user inputs):")
    for f in sorted(inferred):
        print(" -", f)
    print_solutions(inferred)

if __name__ == "__main__":
    main()
