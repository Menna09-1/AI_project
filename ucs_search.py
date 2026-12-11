from core import is_goal, successors, total_cost


def ucs(cap1, cap2, target):
    frontier = [[((0, 0), "Start", 0)]]
    visited = set()
    expanded = 0

    while len(frontier) > 0:
        best = frontier[0]
        for path in frontier:
            if total_cost(path) < total_cost(best):
                best = path
        frontier.remove(best)

        state = best[-1][0]
        if state in visited:
            continue
        visited.add(state)
        expanded = expanded + 1

        if is_goal(state, target):
            return best, expanded

        for new_state, action, cost in successors(state, cap1, cap2):
            if new_state not in visited:
                frontier.append(best + [(new_state, action, cost)])

    return None, expanded
