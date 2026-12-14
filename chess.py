import tkinter as tk

last_move = []
square_size = 100
pieces = {
    "Wn": "♘",
    "Wr": "♖",
    "Wb": "♗",
    "Wq": "♕",
    "Wk": "♔",
    "Wp": "♙",
    "Bn": "♞",
    "Br": "♜",
    "Bb": "♝",
    "Bq": "♛",
    "Bk": "♚",
    "Bp": "♟"
}
board = [["Br", "Bn", "Bb", "Bq", "Bk", "Bb", "Bn", "Br"],
         ["Bp", "Bp", "Bp", "Bp", "Bp", "Bp", "Bp", "Bp"],
         ["", "", "", "", "", "", "", ""],
         ["", "", "", "", "", "", "", ""],
         ["", "", "", "", "", "", "", ""],
         ["", "", "", "", "", "", "", ""],
         ["Wp", "Wp", "Wp", "Wp", "Wp", "Wp", "Wp", "Wp"],
         ["Wr", "Wn", "Wb", "Wq", "Wk", "Wb", "Wn", "Wr"]]
board_buttons = [[None] * 8 for _ in range(8)]

def piece_view(row, col, piece):
    #print(f"Piece {piece} at ({row}, {col}) clicked.")
    global last_move
    
    for move in last_move[::-1]:
        board_buttons[move[0]][move[1]].config(bg="#eeeed2" if (move[0] + move[1]) % 2 == 0 else "#769656")
        last_move.pop()
    
    def pawn_movement(double_step, promotion, double_step_dir, single_step_dir):

        if row == double_step and board[row + double_step_dir][col] == "":
            board_buttons[row + double_step_dir][col].config(bg="yellow")
            last_move.append([row + double_step_dir, col])

        if row + single_step_dir != promotion and board[row + single_step_dir][col] == "":
            board_buttons[row + single_step_dir][col].config(bg="yellow")
            last_move.append([row + single_step_dir, col])
    
        #else:
        #    print("promotion")

    def knight_movement(friendly):
        if friendly == "W":
            friendly_pieces = ["Wp", "Wr", "Wb", "Wq", "Wk", "Wn"]
        else:
            friendly_pieces = ["Bp", "Br", "Bb", "Bq", "Bk", "Bn"]
        knight_moves = [(2, 1), (2, -1), (-2, 1), (-2, -1),
                        (1, 2), (1, -2), (-1, 2), (-1, -2)]
        for move in knight_moves:
            new_row = row + move[0]
            new_col = col + move[1]
            if 0 <= new_row < 8 and 0 <= new_col < 8 and board[new_row][new_col] not in friendly_pieces:
                board_buttons[new_row][new_col].config(bg="yellow")
                last_move.append([new_row, new_col])

            
    if piece == "Wp":
        pawn_movement(6, 0, -2, -1)
    if piece == "Bp":
        pawn_movement(1, 7, 2, 1)
    if piece == "Wn":
        knight_movement("W")
    if piece == "Bn":
        knight_movement("B")

chess_board = tk.Tk()
chess_board.title("Chess Board")
chess_board.geometry(f"{8 * square_size}x{8 * square_size}")

for row in range(8):
    for col in range(8):
        color = "#eeeed2" if (row + col) % 2 == 0 else "#769656"
        frame = tk.Frame(chess_board, width=square_size, height=square_size)
        frame.pack_propagate(False)
        frame.grid(row=row, column=col)

        if board[row][col] in pieces: 
            square = tk.Button(frame,
                            font=("Segoe UI Symbol", int(0.7 * square_size)),
                            activebackground=color,
                            text=pieces[board[row][col]],
                            bg=color,
                            bd=0,
                            command=lambda r=row, c=col, p=board[row][col]: piece_view(r, c, p))
        else:
            square = tk.Button(frame,
                            font=("Segoe UI Symbol", int(0.7 * square_size)),
                            activebackground=color,
                            text="",
                            bg=color,
                            bd=0)
        
        square.pack(fill=tk.BOTH, expand=True)
        board_buttons[row][col] = square

chess_board.mainloop()
