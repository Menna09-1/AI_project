from math import gcd


def is_solvable(cap1, cap2, target):
    if target > cap1 and target > cap2:
        return False
    return target % gcd(cap1, cap2) == 0


def is_goal(state, target):
    return state[0] == target or state[1] == target


def total_cost(path):
    total = 0
    for item in path:
        total = total + item[2]
    return total


def successors(state, cap1, cap2):
    a = state[0]
    b = state[1]
    result = []
    if a < cap1:
        result.append(((cap1, b), "Fill jug 1", cap1 - a))
    if b < cap2:
        result.append(((a, cap2), "Fill jug 2", cap2 - b))
    if a > 0:
        result.append(((0, b), "Empty jug 1", a))
    if b > 0:
        result.append(((a, 0), "Empty jug 2", b))
    if a > 0 and b < cap2:
        amount = min(a, cap2 - b)
        result.append(((a - amount, b + amount), "Pour jug 1 into jug 2", amount))
    if b > 0 and a < cap1:
        amount = min(b, cap1 - a)
        result.append(((a + amount, b - amount), "Pour jug 2 into jug 1", amount))
    return result


# ===== التجربة (بتشتغل بس لما تشغّلي core.py مباشرة) =====
if __name__ == "__main__":
    print(successors((0, 0), 4, 3))
    print(is_solvable(4, 6, 5))
    print(is_solvable(4, 3, 2))
    print(is_goal((4, 2), 2))
    print(total_cost([((0, 0), "Start", 0), ((0, 3), "Fill jug 2", 3)]))