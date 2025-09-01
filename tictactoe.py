import math

X = "X"
O = "O"
EMPTY = None

def initial_state():
    """
    Returns starting state of the board.
    """
    return [[EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY],
            [EMPTY, EMPTY, EMPTY]]

def player(board):
    """
    Returns player who has the next turn on a board.
    """
    count_x = sum(row.count(X) for row in board)
    count_o = sum(row.count(O) for row in board)
    return X if count_x == count_o else O

def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    possible_actions = set()
    for i in range(3):
        for j in range(3):
            if board[i][j] is EMPTY:
                possible_actions.add((i, j))
    return possible_actions

def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """
    i, j = action
    if board[i][j] is not EMPTY:
        raise Exception("Invalid action")
    new_board = [row[:] for row in board]
    new_board[i][j] = player(board)
    return new_board

def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    for player_symbol in [X, O]:
        # Check rows
        if any(all(cell == player_symbol for cell in row) for row in board):
            return player_symbol

        # Check columns
        if any(all(board[i][j] == player_symbol for i in range(3)) for j in range(3)):
            return player_symbol

        # Check diagonals
        if all(board[i][i] == player_symbol for i in range(3)) or all(board[i][2 - i] == player_symbol for i in range(3)):
            return player_symbol

    return None

def terminal(board):
    """
    Returns True if the game is over, False otherwise.
    """
    return winner(board) is not None or all(all(cell is not EMPTY for cell in row) for row in board)

def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    result = winner(board)
    if result == X:
        return 1
    elif result == O:
        return -1
    else:
        return 0

def minimax(board):
    """
    Returns the optimal action for the current player on the board.
    """
    if terminal(board):
        return None

    current_player = player(board)

    if current_player == X:
        _, move = max_value(board, float("-inf"), float("inf"))
    else:
        _, move = min_value(board, float("-inf"), float("inf"))

    return move

def max_value(board, alpha, beta):
    if terminal(board):
        return utility(board), None

    v = float("-inf")
    optimal_move = None

    for action in actions(board):
        min_result, _ = min_value(result(board, action), alpha, beta)
        if min_result > v:
            v = min_result
            optimal_move = action

        alpha = max(alpha, v)
        if alpha >= beta:
            break

    return v, optimal_move

def min_value(board, alpha, beta):
    if terminal(board):
        return utility(board), None

    v = float("inf")
    optimal_move = None

    for action in actions(board):
        max_result, _ = max_value(result(board, action), alpha, beta)
        if max_result < v:
            v = max_result
            optimal_move = action

        beta = min(beta, v)
        if beta <= alpha:
            break

    return v, optimal_move
