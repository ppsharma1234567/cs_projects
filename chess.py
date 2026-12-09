import tkinter as tk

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

def piece_movement(row, col, piece):
    pass  # Placeholder for future implementation of piece movement logic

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
                            command=lambda r=row, c=col: piece_movement(r, c, pieces[board[row][col]]))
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
