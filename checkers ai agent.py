import math

EMPTY, PLAYER, AI = '.', 'P', 'A'

board = [[EMPTY]*8 for _ in range(8)]
board[5][0] = PLAYER
board[2][1] = AI

def evaluate(board):
    return sum(row.count(AI) - row.count(PLAYER) for row in board)

def minimax(board, depth, alpha, beta, maximizing):
    if depth == 0:
        return evaluate(board)

    if maximizing:
        max_eval = -math.inf
        for move in generate_moves(board, AI):
            eval = minimax(move, depth-1, alpha, beta, False)
            max_eval = max(max_eval, eval)
            alpha = max(alpha, eval)
            if beta <= alpha:
                break
        return max_eval
    else:
        min_eval = math.inf
        for move in generate_moves(board, PLAYER):
            eval = minimax(move, depth-1, alpha, beta, True)
            min_eval = min(min_eval, eval)
            beta = min(beta, eval)
            if beta <= alpha:
                break
        return min_eval

def generate_moves(board, player):
    return [board]

best_score = minimax(board, 3, -math.inf, math.inf, True)
print("Best score for AI:", best_score)
