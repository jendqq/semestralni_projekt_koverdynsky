import sys
import random  
import chess


#zakladni ohodnoceni figurek, bude se upravovat podle pozice a dulezitosti figurky
VALUES = {
    chess.PAWN: 100,
    chess.KNIGHT: 320,
    chess.BISHOP: 330,
    chess.ROOK: 500,
    chess.QUEEN: 900,
    chess.KING: 20000
}

def evaluate_board(board):
    if board.is_checkmate():
        # Pokud je na tahu bílý a má mat vyhrál černý (-99999) jinak vyhrál bílý (+99999)
        return -99999 if board.turn == chess.WHITE else 99999
    if board.is_stalemate() or board.is_insufficient_material():
        return 0

    score = 0
    for piece_type, value in VALUES.items():
        score += len(board.pieces(piece_type, chess.WHITE)) * value
        score -= len(board.pieces(piece_type, chess.BLACK)) * value

    return score

def minimax():
    pass

def get_best_move():
    pass

def main():
    board = chess.Board()

    while True:
        command = sys.stdin.readline().strip()
        if not command:
            continue

        if command == "uci":
            print("id name ChessBot")
            print("id author JanKoverdynsky")
            print("uciok")
            sys.stdout.flush()

        elif command == "isready":
            print("readyok")
            sys.stdout.flush()

        elif command.startswith("position"):
            parts = command.split() 
            
            if "startpos" in parts:
                board.set_fen(chess.STARTING_FEN)
            
            if "moves" in parts:
                moves_index = parts.index("moves") + 1
                for move_uci in parts[moves_index:]:
                    board.push_uci(move_uci)

        elif command.startswith("go"):
            legal_moves = list(board.legal_moves)

            #zatím náhodný tah později tah podle algoritmu
            if legal_moves:
                best_move = random.choice(legal_moves)
                print(f"bestmove {best_move.uci()}")
                sys.stdout.flush()


        elif command == "quit":
            break

if __name__ == "__main__":
    main()
