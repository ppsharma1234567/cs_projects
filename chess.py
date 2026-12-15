import tkinter as tk

'''
WHEN UPDATING THE BOARD, MAKE SURE TO UPDATE VISUALLY USING "board_buttons" AND IN BACKEND USING "board"
ONLY UPDATING THE BOARD VISUALLY WILL CAUSE PIECES FROM NOT BEING ABLE TO REGISTER NEW MOVES

TO-DO:
PAWN PROMOTION
KING CASTLING
WORK ON AI
'''

switch = False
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

def clear_board():
        global last_move
        '''Goes through the last_move list and resets the background color of the squares to their original color.'''
        for move in last_move[::-1]:
            board_buttons[move[0]][move[1]].config(text=pieces[board[move[0]][move[1]]] if board[move[0]][move[1]] in pieces else "",
                                                   bg="#eeeed2" if (move[0] + move[1]) % 2 == 0 else "#769656",
                                                   command=lambda r=move[0], c=move[1], p=board[move[0]][move[1]]: piece_view(r, c, p) if p in pieces else None)
            last_move.pop()

def piece_view(row, col, piece):
    #print(f"Piece {piece} at ({row}, {col}) clicked.")

    clear_board()
    
    def pawn_movement(double_step, promotion, double_step_dir, single_step_dir, piece, friendly):
        '''
        double_step: checks if the pawn is at the row where a double step can occur
        promotion: checks if the pawn is at the row where a promotion can occur
        double_step_dir: the value that gets added to the "row" variable to move the pawn two spaces
        single_step_dir: the value that gets added to the "row" variable to move the pawn one space
        piece: the code for the piece being move that is used to reference it in code and to dictate display
        freindly: checks to see what enemy pieces are and checks if pawn can attack sideways
        '''
        if friendly == "W":
            enemy = ["Br", "Bn", "Bb", "Bq", "Bk", "Bp"]
        else:
            enemy = ["Wr", "Wn", "Wb", "Wq", "Wk", "Wp"]

        if row == double_step and board[row + double_step_dir][col] == "":
            board_buttons[row + double_step_dir][col].config(bg="yellow", command=lambda r=row + double_step_dir, c=col, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + double_step_dir, col])

        if row + single_step_dir != promotion and board[row + single_step_dir][col] == "":
            board_buttons[row + single_step_dir][col].config(bg="yellow", command=lambda r=row + single_step_dir, c=col, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col])

        if row + single_step_dir != promotion and col+1 < 7 and board[row + single_step_dir][col+1] in enemy:
            board_buttons[row + single_step_dir][col+1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col+1, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col+1])

        if row + single_step_dir != promotion and col-1 > 0 and board[row + single_step_dir][col-1] in enemy:
            board_buttons[row + single_step_dir][col-1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col-1, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col-1])
    
        ### add promotion here

    '''
    friendly: the colour of the piece being moved. A piece cannot attack its own colour, so this is used to determine where the piece can move to
    piece: the code for the piece being move that is used to reference it in code and to dictate display
    '''
    def knight_movement(friendly, piece):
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
                board_buttons[new_row][new_col].config(bg="yellow", command=lambda r=new_row, c=new_col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([new_row, new_col])

    def bishop_movement(friendly, piece):
        if friendly == "W":
            friendly_pieces = ["Wp", "Wr", "Wb", "Wq", "Wk", "Wn"]
        else:
            friendly_pieces = ["Bp", "Br", "Bb", "Bq", "Bk", "Bn"]
        directions = [(1, 1), (1, -1), (-1, 1), (-1, -1)]
        for direction in directions:
            new_row, new_col = row + direction[0], col + direction[1]
            while 0 <= new_row < 8 and 0 <= new_col < 8:
                if board[new_row][new_col] in friendly_pieces:
                    break
                board_buttons[new_row][new_col].config(bg="yellow", command=lambda r=new_row, c=new_col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([new_row, new_col])
                if board[new_row][new_col] != "":
                    break
                new_row += direction[0]
                new_col += direction[1]

    def rook_movement(friendly, piece):
        if friendly == "W":
            friendly_pieces = ["Wp", "Wr", "Wb", "Wq", "Wk", "Wn"]
        else:
            friendly_pieces = ["Bp", "Br", "Bb", "Bq", "Bk", "Bn"]
        directions = [(1, 0), (-1, 0), (0, 1), (0, -1)]
        for direction in directions:
            new_row, new_col = row + direction[0], col + direction[1]
            while 0 <= new_row < 8 and 0 <= new_col < 8:
                if board[new_row][new_col] in friendly_pieces:
                    break
                board_buttons[new_row][new_col].config(bg="yellow", command=lambda r=new_row, c=new_col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([new_row, new_col])
                if board[new_row][new_col] != "":
                    break
                new_row += direction[0]
                new_col += direction[1]

    def queen_movement(friendly, piece):
        bishop_movement(friendly, piece)
        rook_movement(friendly, piece)

    def king_movement(friendly, piece):
        if friendly == "W":
            friendly_pieces = ["Wp", "Wr", "Wb", "Wq", "Wk", "Wn"]
        else:
            friendly_pieces = ["Bp", "Br", "Bb", "Bq", "Bk", "Bn"]
        king_moves = [(1, 0), (-1, 0), (0, 1), (0, -1),
                      (1, 1), (1, -1), (-1, 1), (-1, -1)]
        for move in king_moves:
            new_row = row + move[0]
            new_col = col + move[1]
            if 0 <= new_row < 8 and 0 <= new_col < 8 and board[new_row][new_col] not in friendly_pieces:
                board_buttons[new_row][new_col].config(bg="yellow", command=lambda r=new_row, c=new_col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([new_row, new_col])
    
    #Pawn movement
    if piece == "Wp" and not switch:
        pawn_movement(6, 0, -2, -1, "Wp", "W")
    if piece == "Bp" and switch:
        pawn_movement(1, 7, 2, 1, "Bp", "B")

    #King movement
    if piece == "Wk" and not switch:
        king_movement("W", "Wk")
    if piece == "Bk" and switch:
        king_movement("B", "Bk")

    #Knight movement
    if piece == "Wn" and not switch:
        knight_movement("W", "Wn")
    if piece == "Bn" and switch:
        knight_movement("B", "Bn")

    #Bishop movement
    if piece == "Wb" and not switch:
        bishop_movement("W", "Wb")
    if piece == "Bb" and switch:
        bishop_movement("B", "Bb")

    #Rook movement
    if piece == "Wr" and not switch:
        rook_movement("W", "Wr")
    if piece == "Br" and switch:
        rook_movement("B", "Br")

    #Queen movement
    if piece == "Wq" and not switch:
        queen_movement("W", "Wq")
    if piece == "Bq" and switch:
        queen_movement("B", "Bq")

def move_piece(prev_row, prev_col, new_row, new_col, piece):
    global switch
    '''
    prev_row and prev_col: row and column of the piece being moved
    new_row and new_col: row and column of the square the piece is being moved to
    piece: the code for the piece being move that is used to reference it in code and to dictate display
    '''
    prev_square = board_buttons[prev_row][prev_col]
    new_square = board_buttons[new_row][new_col]

    #resets previous square to original colour, removes piece and command from it
    prev_square.config(text="",
                       bg="#eeeed2" if (prev_row + prev_col) % 2 == 0 else "#769656",
                       command="")

    #updates new square to have the piece, original colour and command to move it
    new_square.config(text=pieces[piece],
                      bg="#eeeed2" if (new_row + new_col) % 2 == 0 else "#769656",
                      command=lambda r=new_row, c=new_col, p=piece: piece_view(r, c, p))
    board[prev_row][prev_col] = ""
    board[new_row][new_col] = piece
    clear_board()
    switch = not switch

chess_board = tk.Tk()
chess_board.title("Chess Board")
chess_board.geometry(f"{8 * square_size}x{8 * square_size}")

#draw board
def draw_board():
    for row in range(8):
        for col in range(8):
            color = "#eeeed2" if (row + col) % 2 == 0 else "#769656"
            #frame is used to force the button's size to be continuous and unchanging
            frame = tk.Frame(chess_board, width=square_size, height=square_size)
            #stops button from allowing frame to stretch to fit the button's size, which would cause the board to be uneven
            frame.pack_propagate(False)
            frame.grid(row=row, column=col)

            #assigns command if the button contains a piece according to board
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

            #forces the button to fill the frame, which is used to force the button's size to be continuous and unchanging
            square.pack(fill=tk.BOTH, expand=True)
            board_buttons[row][col] = square

draw_board()
chess_board.mainloop()
