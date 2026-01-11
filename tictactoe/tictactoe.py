"""
Tic Tac Toe Player
"""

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
    x_sum = sum(row.count(X) for row in board)
    o_sum = sum(row.count(O) for row in board)

    if x_sum == o_sum:
        return X
    else:
        return O


def actions(board):
    """
    Returns set of all possible actions (i, j) available on the board.
    """
    actions = set()

    for i in range(3):
        for j in range (3):
            if board[i][j] == EMPTY:
                actions.add((i, j))
    return actions


def result(board, action):
    """
    Returns the board that results from making move (i, j) on the board.
    """

    i = action[0]
    j = action[1]

    if board[i][j] is not EMPTY:
        raise Exception("Invalid move")

    board1 = [row.copy() for row in board]
    board1[i][j] = player(board)

    return board1


def winner(board):
    """
    Returns the winner of the game, if there is one.
    """
    lines = []

    lines.append([board[0][0], board[1][1], board[2][2]])
    lines.append([board[0][2], board[1][1], board[2][0]])

    for i in range(3):
        lines.append(board[i])
        lines.append([board[0][i], board[1][i], board[2][i]])

    for line in lines:
        if line[0] is not None and line.count(line[0]) == 3:
            return line[0]

    return None

def terminal(board):
    """
    Returns True if game is over, False otherwise.
    """
    w = winner(board)

    if w == "X" or w == "O":
        return True

    for i in range(3):
        for j in range (3):
            if board[i][j] == EMPTY:
                return False
    return True


def utility(board):
    """
    Returns 1 if X has won the game, -1 if O has won, 0 otherwise.
    """
    
    w = winner(board)

    if w == "X":
        return 1
    if w == "O":
        return -1
    
    return 0


def minimax(board):
    """
    Returns the optimal action (i, j) for the current player on the board.
    """

    if terminal(board):
        return None

    current = player(board)

    topMove = None

    if current == X:
        topScore = -math.inf
        for action in actions(board):
            new_board = result(board, action)
            score = minimax_score(new_board)
            if score > topScore:
                topScore = score
                topMove = action

    else:    
        topScore = math.inf
        for action in actions(board):
            new_board = result(board, action)
            score = minimax_score(new_board)
            if score < topScore:
                topScore = score
                topMove = action

    return topMove

def minimax_score(board):
    """
    Recursively returns the minimax score for a given board state.
    +1 if X will win
    -1 if O will win
     0 if tie
    """

    if terminal(board):
        return utility(board)

    currentP = player(board)

    if currentP == X:
        best = -math.inf
        for action in actions(board):
            score = minimax_score(result(board, action))
            best = max(best, score)
        return best

    else:
        best = math.inf
        for action in actions(board):
            score = minimax_score(result(board, action))
            best = min(best, score)
        return best











