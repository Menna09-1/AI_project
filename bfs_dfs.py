from core import is_goal, successors


def bfs(cap1, cap2, target):
    queue = [[((0, 0), "Start", 0)]]
    visited = set()
    expanded = 0

    while len(queue) > 0:
        path = queue.pop(0)
        state = path[-1][0]
        if state in visited:
            continue
        visited.add(state)
        expanded = expanded + 1
        if is_goal(state, target):
            return path, expanded
        for new_state, action, cost in successors(state, cap1, cap2):
            if new_state not in visited:
                queue.append(path + [(new_state, action, cost)])
    return None, expanded


def dfs(cap1, cap2, target):
    stack = [[((0, 0), "Start", 0)]]
    visited = set()
    expanded = 0

    while len(stack) > 0:
        path = stack.pop()
        state = path[-1][0]
        if state in visited:
            continue
        visited.add(state)
        expanded = expanded + 1
        if is_goal(state, target):
            return path, expanded
        for new_state, action, cost in reversed(successors(state, cap1, cap2)):
            if new_state not in visited:
                stack.append(path + [(new_state, action, cost)])
    return None, expanded