import random
from rules import is_move_legal
from settings import PIECE_VALUES

BOARD_SIZE = 8

def get_all_legal_moves(board, color, moved_pieces, en_passant_target):
    moves = []
    for start_row in range(BOARD_SIZE):
        for start_col in range(BOARD_SIZE):
            piece = board[start_row][start_col]
            if piece is None:
                continue
            is_white = piece.isupper()
            if color == "w" and not is_white:
                continue
            if color == "b" and is_white:
                continue

            for end_row in range(BOARD_SIZE):
                for end_col in range(BOARD_SIZE):
                    if is_move_legal(board, start_row, start_col, end_row, end_col,
                                     piece, moved_pieces, en_passant_target):
                        moves.append((start_row, start_col, end_row, end_col))

    return moves

def choose_random_move(board, color, moved_pieces, en_passant_target):
    moves = get_all_legal_moves(board, color, moved_pieces, en_passant_target)
    if not moves:
        return None
    return random.choice(moves)

def choose_greedy_move(board, color, moved_pieces, en_passant_target):
    moves = get_all_legal_moves(board, color, moved_pieces, en_passant_target)
    if not moves:
        return None

    def capture_value(move):
        sr, sc, er, ec = move
        piece = board[sr][sc]
        target = board[er][ec]

        if target is not None:
            return PIECE_VALUES.get(target.upper(), 0)

        if (piece == "P" or piece == "p") and sc != ec:
            side_piece = board[sr][ec]
            if side_piece is not None:
                return PIECE_VALUES.get(side_piece.upper(), 0)

        return 0

    best_value = max(capture_value(m) for m in moves)
    if best_value == 0:
        return random.choice(moves)

    best_value = [m for m in moves if capture_value(m) == best_value]
    return random.choice(best_value)