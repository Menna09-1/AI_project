from core import is_goal, successors


def depth_limited(cap1, cap2, target, limit):
    stack = [[((0, 0), "Start", 0)]]
    best_depth = {}
    expanded = 0
    cutoff = False

    while len(stack) > 0:
        path = stack.pop()
        state = path[-1][0]
        depth = len(path) - 1

        if state in best_depth and best_depth[state] <= depth:
            continue
        best_depth[state] = depth
        expanded = expanded + 1

        if is_goal(state, target):
            return path, expanded, cutoff

        if depth < limit:
            for new_state, action, cost in reversed(successors(state, cap1, cap2)):
                stack.append(path + [(new_state, action, cost)])
        else:
            cutoff = True

    return None, expanded, cutoff


def ids(cap1, cap2, target):
    total_expanded = 0
    max_limit = (cap1 + 1) * (cap2 + 1)

    for limit in range(0, max_limit + 1):
        path, expanded, cutoff = depth_limited(cap1, cap2, target, limit)
        total_expanded = total_expanded + expanded
        if path is not None:
            return path, total_expanded
        if not cutoff:
            break

    return None, total_expanded