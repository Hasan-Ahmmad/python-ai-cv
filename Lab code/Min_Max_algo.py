"""
Lab: Adversarial Search -- Minimax and Alpha-BetaPruning
Part A : game trees stored as nested Python lists
Part B : Tic-Tac-Toe (X = MAX, O = MIN)
"""
import math

# ======================================================================
# PART A -- GAME TREES AS NESTED LISTS
# A leaf is a number (its utility); an internalnode is a list of children.
# ======================================================================
def minimax(node, is_max, stats):
    """Plain minimax.stats['leaves'] counts evaluated leaves."""
    if not isinstance(node, list): # terminal node
       stats["leaves"] += 1
       return node
    values = [minimax(child, not is_max, stats) for child in node]
    return max(values) if is_max else min(values)


def alphabeta(node, is_max, alpha, beta, stats, visited=None):
    """Minimaxwith alpha-beta pruning.
    stats['leaves']: leaves evaluated
    stats['cutoffs']: number of times a cutoff happened
    visited :optional list that records leaves in evaluation order
    """
    if not isinstance(node, list):
       stats["leaves"] += 1
       if visited is not None:
           visited.append(node)
       return node
    if is_max:
       value = -math.inf
       for child in node:
           value = max(value, alphabeta(child, False, alpha, beta, stats, visited))
           alpha = max(alpha, value)
           if alpha >= beta: # beta cut-off
              stats["cutoffs"] += 1
              break
       return value
    else:
       value = math.inf
       for child in node:
           value = min(value, alphabeta(child, True, alpha, beta, stats, visited))
           beta = min(beta, value)
           if alpha >= beta: # alpha cut-off
              stats["cutoffs"] += 1
              break
       return value


def best_root_move(tree, is_max=True):
    """Index ofthe best child of the root according to minimax."""
    scores = [minimax(c, not is_max, {"leaves": 0}) for c in tree]
    best = max(scores) if is_max else min(scores)
    return scores.index(best), scores


def run_tree(tree, is_max=True):
    s1 = {"leaves": 0}
    v1 = minimax(tree, is_max, s1)
    s2 = {"leaves": 0, "cutoffs": 0}
    seen = []
    v2 = alphabeta(tree, is_max, -math.inf, math.inf, s2, seen)
    assert v1 == v2, "alpha-beta must return the same value as minimax"
    print(f"Minimax value : {v1} (leaves evaluated = {s1['leaves']})")
    print(f"Alpha-beta value : {v2} (leaves evaluated = {s2['leaves']}, cutoffs = {s2['cutoffs']})")
    print(f"Leaves in order : {seen}")
    idx, scores = best_root_move(tree, is_max)
    print(f"Root child values : {scores} -> best move = child {idx + 1}")


# ======================================================================
# PART B -- TIC-TAC-TOE
# Board = list of 9 cells: 'X', 'O' or ' '. Utility:+1 X wins, -1 O wins, 0 draw
# ======================================================================
LINES = [(0,1,2),(3,4,5),(6,7,8),(0,3,6),(1,4,7),(2,5,8),(0,4,8),(2,4,6)]

def winner(b):
    for i, j, k in LINES:
       if b[i] != ' ' and b[i] == b[j] == b[k]:
           return b[i]
    return None

def moves(b):
    return [i for i in range(9) if b[i] == ' ']

def utility(b):
    w = winner(b)
    return 1 if w == 'X' else -1 if w == 'O' else 0

def ttt_minimax(b, player, stats):
    stats["nodes"] += 1
    if winner(b) or not moves(b):
       return utility(b)
    scores = []
    for m in moves(b):
       b[m] = player
       scores.append(ttt_minimax(b, 'O' if player == 'X' else 'X', stats))
       b[m] = ' '
    return max(scores) if player == 'X' else min(scores)

def ttt_alphabeta(b, player, alpha, beta, stats):
    stats["nodes"] += 1
    if winner(b) or not moves(b):
       return utility(b)
    if player == 'X':
       value = -math.inf
       for m in moves(b):
           b[m] = 'X'
           value = max(value, ttt_alphabeta(b, 'O', alpha, beta, stats))
           b[m] = ' '
           alpha = max(alpha, value)
           if alpha >= beta:
              break
       return value
    value = math.inf
    for m in moves(b):
       b[m] = 'O'
       value = min(value, ttt_alphabeta(b, 'X', alpha, beta, stats))
       b[m] = ' '
       beta = min(beta, value)
       if alpha >= beta:
           break
    return value

def best_move(b, player):
    """Return(best cell, value) using alpha-beta."""
    best, best_val = None, None
    for m in moves(b):
       b[m] = player
       v = ttt_alphabeta(b, 'O' if player == 'X' else 'X', -math.inf, math.inf, {"nodes": 0})
       b[m] = ' '
       better = best_val is None or (v > best_val if player == 'X' else v < best_val)
       if better:
           best, best_val = m, v
    return best, best_val

def show(b):
    for r in range(3):
       print(' ' + ' | '.join(b[3*r:3*r+3]))
       if r < 2:
           print('---+---+---')

def compare_from(board, player):
    s1, s2 = {"nodes": 0}, {"nodes": 0}
    v1 = ttt_minimax(board[:], player, s1)
    v2 = ttt_alphabeta(board[:], player, -math.inf, math.inf, s2)
    print(f"Minimax : value = {v1:2d}, nodes = {s1['nodes']}")
    print(f"Alpha-beta : value = {v2:2d}, nodes = {s2['nodes']}")
    print(f"Reduction : {100 * (1 - s2['nodes'] / s1['nodes']):.1f} %")


if __name__ == "__main__":
    print("=== PART A: classic textbook tree (MAX at root) ===")
    run_tree([[3, 12, 8], [2, 4, 6], [14, 5, 2]], is_max=True)

    print("\n=== PART B: Tic-Tac-Toe ===")
    board = list("XO X O") # X to move
    show(board)
    cell, val = best_move(board, 'X')
    print(f"Best move for X: cell {cell}, game value = {val}")
    print("\nFull game tree from the EMPTY board (X to move):")
    compare_from([' '] * 9, 'X')