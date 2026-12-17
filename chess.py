import tkinter as tk

'''
WHEN UPDATING THE BOARD, MAKE SURE TO UPDATE VISUALLY USING "board_buttons" AND IN BACKEND USING "board"
ONLY UPDATING THE BOARD VISUALLY WILL CAUSE PIECES FROM NOT BEING ABLE TO REGISTER NEW MOVES

TO-DO:
WORK ON AI
'''

white_win = False
black_win = False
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

#piece values
piece_values = {"p": 1, "b": 3, "n": 3, "r": 5, "q": 9}

pawn_grid = [
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00],
    [0.50, 0.50, 0.50, 0.50, 0.50, 0.50, 0.50, 0.50],
    [0.10, 0.10, 0.20, 0.30, 0.30, 0.20, 0.10, 0.10],
    [0.05, 0.05, 0.10, 0.25, 0.25, 0.10, 0.05, 0.05],
    [0.00, 0.00, 0.00, 0.20, 0.20, 0.00, 0.00, 0.00],
    [0.05, 0.00, 0.00, 0.10, 0.10, 0.00, 0.00, 0.05],
    [0.05, 0.10, 0.10, 0.00, 0.00, 0.10, 0.10, 0.05],
    [0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00, 0.00]
]

knight_grid = [
    [0.00, 0.10, 0.40, 0.40, 0.40, 0.40, 0.10, 0.00],
    [0.10, 0.40, 0.70, 0.80, 0.80, 0.70, 0.40, 0.10],
    [0.40, 0.80, 0.90, 0.90, 0.90, 0.90, 0.80, 0.40],
    [0.40, 0.70, 0.90, 1.00, 1.00, 0.90, 0.70, 0.40],
    [0.40, 0.80, 0.90, 1.00, 1.00, 0.90, 0.80, 0.40],
    [0.40, 0.70, 0.90, 0.90, 0.90, 0.90, 0.70, 0.40],
    [0.10, 0.40, 0.70, 0.70, 0.70, 0.70, 0.40, 0.10],
    [0.00, 0.10, 0.40, 0.40, 0.40, 0.40, 0.10, 0.00]
]

bishop_grid = [
    [0.00, 0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.00],
    [0.30, 0.80, 0.60, 0.60, 0.60, 0.60, 0.80, 0.30],
    [0.30, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.30],
    [0.30, 0.60, 1.00, 1.00, 1.00, 1.00, 0.60, 0.30],
    [0.30, 0.80, 0.80, 1.00, 1.00, 0.80, 0.80, 0.30],
    [0.30, 0.60, 0.80, 1.00, 1.00, 0.80, 0.60, 0.30],
    [0.30, 0.60, 0.60, 0.60, 0.60, 0.60, 0.60, 0.30],
    [0.00, 0.30, 0.30, 0.30, 0.30, 0.30, 0.30, 0.00]
]

rook_grid = [
    [1.00, 1.00, 1.50, 2.00, 2.00, 1.50, 1.00, 1.00],
    [1.50, 2.00, 2.00, 2.00, 2.00, 2.00, 2.00, 1.50],
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [0.00, 1.00, 1.00, 1.00, 1.00, 1.00, 1.00, 0.00],
    [1.00, 1.00, 1.50, 2.00, 2.00, 1.50, 1.00, 1.00]
]

queen_grid = [
    [0.00, 0.67, 0.67, 1.00, 1.00, 0.67, 0.67, 0.00],
    [0.67, 1.33, 1.67, 1.33, 1.33, 1.33, 1.33, 0.67],
    [0.67, 1.67, 1.67, 1.67, 1.67, 1.67, 1.33, 0.67],
    [1.00, 1.33, 1.67, 1.67, 1.67, 1.67, 1.33, 1.00],
    [1.33, 1.33, 1.67, 1.67, 1.67, 1.67, 1.33, 1.00],
    [0.67, 1.33, 1.67, 1.67, 1.67, 1.67, 1.33, 0.67],
    [0.67, 1.33, 1.33, 1.33, 1.33, 1.33, 1.33, 0.67],
    [0.00, 0.67, 0.67, 1.00, 1.00, 0.67, 0.67, 0.00]
]

board_buttons = [[None] * 8 for _ in range(8)]
promote_buttons = []
wking_castle = [True, True]
bking_castle = [True, True]

eval_grid = {"p": pawn_grid, "n": knight_grid, "b": bishop_grid, "r": rook_grid, "q": queen_grid}

def evaluate_position():
    global board, eval_grid, piece_values, white_win, black_win
    eval = 0
    
    for row in range(8):
        for col in range(8):
            curr_piece = board[row][col]
            if curr_piece != "":
                colour = curr_piece[0]
                piece_type = curr_piece[1]
                if piece_type != "k":
                    if colour == "W":
                        eval += (piece_values[piece_type] + eval_grid[piece_type][row][col])
                    else:
                        eval -= (piece_values[piece_type] + eval_grid[piece_type][7-row][col])

    
    if not white_win and not black_win:
        if eval >= 9:
            for frame in eval_display:
                frame.config(bg="white")
        elif eval >= 6 and eval < 9:
            for n in range(len(eval_display)):
                if n == 5:
                    eval_display[n].config(bg="black")
                else:
                    eval_display[n].config(bg="white")
        elif eval >= 3 and eval < 6:
            for n in range(len(eval_display)):
                if n == 5 or n == 4:
                    eval_display[n].config(bg="black")
                else:
                    eval_display[n].config(bg="white")
        elif eval >= -3 and eval < 3:
            for n in range(len(eval_display)):
                if n == 0 or n == 1 or n == 2:
                    eval_display[n].config(bg="white")
                else:
                    eval_display[n].config(bg="black")
        elif eval >= -6 and eval < -3:
            for n in range(len(eval_display)):
                if n == 0 or n == 1:
                    eval_display[n].config(bg="white")
                else:
                    eval_display[n].config(bg="black")
        elif eval >= -9 and eval < -6:
            for n in range(len(eval_display)):
                if n == 0:
                    eval_display[n].config(bg="white")
                else:
                    eval_display[n].config(bg="black")
        elif eval < -9:
            for frame in eval_display:
                        frame.config(bg="black")

    else:
        print(white_win, black_win)
        if white_win:
            for frame in eval_display:
                frame.config(bg="white") 
        else:
            for frame in eval_display:
                frame.config(bg="black") 

def flip_board():
    global switch
    
    for row in range(8):
        for col in range(8):
            actual_row = 7-row if not switch else row
            #print(pieces[board[row][col]] if board[actual_row][col] in pieces else " ", end=" ")
            if board[actual_row][col] in pieces:
                board_buttons[row][col].config(text=pieces[board[actual_row][col]] if board[actual_row][col] in pieces else " ",
                                            command=lambda r=row, c=col, p=board[actual_row][col]: piece_view(r, c, p))
            else:
                board_buttons[row][col].config(text="", command=None)

    switch = not switch

def clear_board():
        global last_move
        '''Goes through the last_move list and resets the background color of the squares to their original color.'''
        for move in last_move[::-1]:
            board_buttons[move[0]][move[1]].config(text=pieces[board[move[0]][move[1]]] if board[move[0]][move[1]] in pieces else "",
                                                   bg="#eeeed2" if (move[0] + move[1]) % 2 == 0 else "#769656",
                                                   command=lambda r=move[0], c=move[1], p=board[move[0]][move[1]]: piece_view(r, c, p) if p in pieces else None)
            last_move.pop()

def piece_view(row, col, piece):
    global switch
    #print(f"Piece {piece} at ({row}, {col}) clicked. {switch}")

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

        #forward movement
        if row + single_step_dir != promotion and board[row + single_step_dir][col] == "":
            board_buttons[row + single_step_dir][col].config(bg="yellow", command=lambda r=row + single_step_dir, c=col, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col])

            if row == double_step and board[row + double_step_dir][col] == "":
                board_buttons[row + double_step_dir][col].config(bg="yellow", command=lambda r=row + double_step_dir, c=col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([row + double_step_dir, col])

        elif row + single_step_dir == promotion and board[row + single_step_dir][col] == "":

            board_buttons[row + single_step_dir][col].config(bg="yellow", command=lambda r=row + single_step_dir, c=col: pawn_promotion(row, col, r, c, friendly))
            last_move.append([row + single_step_dir, col])


        if row + single_step_dir != promotion and col+1 < 7 and board[row + single_step_dir][col+1] in enemy:
            board_buttons[row + single_step_dir][col+1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col+1, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col+1])
        elif row + single_step_dir == promotion and col+1 < 7 and board[row + single_step_dir][col+1] in enemy:
            board_buttons[row + single_step_dir][col+1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col+1: pawn_promotion(row, col, r, c, friendly))
            last_move.append([row + single_step_dir, col+1])         

        if row + single_step_dir != promotion and col-1 > 0 and board[row + single_step_dir][col-1] in enemy:
            board_buttons[row + single_step_dir][col-1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col-1, p=piece: move_piece(row, col, r, c, p))
            last_move.append([row + single_step_dir, col-1])
        elif row + single_step_dir == promotion and col-1 > 0 and board[row + single_step_dir][col-1] in enemy:
            board_buttons[row + single_step_dir][col-1].config(bg="yellow", command=lambda r=row + single_step_dir, c=col-1: pawn_promotion(row, col, r, c, friendly))
            last_move.append([row + single_step_dir, col-1])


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
        castle_moves = [(0, 2), (0, -3)]
        for move in king_moves:
            new_row = row + move[0]
            new_col = col + move[1]
            if 0 <= new_row < 8 and 0 <= new_col < 8 and board[new_row][new_col] not in friendly_pieces:
                board_buttons[new_row][new_col].config(bg="yellow", command=lambda r=new_row, c=new_col, p=piece: move_piece(row, col, r, c, p))
                last_move.append([new_row, new_col])

        if wking_castle[1] and friendly == "W" and board[row][col+2] == "" and board[row][col+1] == "":
            board_buttons[row][col+2].config(bg="yellow", command=lambda: castle(7, 4, 7, 7, 7, 6, 7, 5, "Wk", "Wr"))
            last_move.append([row, col+2])
            
        if wking_castle[0] and friendly == "W" and board[row][col-3] == "" and board[row][col-2] == "" and board[row][col-1] =="":
            board_buttons[row][col-3].config(bg="yellow", command=lambda: castle(7, 4, 7, 0, 7, 1, 7, 2, "Wk", "Wr"))
            last_move.append([row, col-3])

        if bking_castle[1] and friendly == "B" and board[row][col+2] == "" and board[row][col+1] == "":
            board_buttons[row][col+2].config(bg="yellow", command=lambda: castle(0, 4, 0, 7, 0, 6, 0, 5, "Bk", "Br"))
            last_move.append([row, col+2])
            
        if bking_castle[0] and friendly == "B" and board[row][col-3] == "" and board[row][col-2] == "" and board[row][col-1] =="":
            board_buttons[row][col-3].config(bg="yellow", command=lambda: castle(0, 4, 0, 0, 0, 1, 0, 2, "Bk", "Br"))
            last_move.append([row, col-3])
    
    #Pawn movement
    if piece == "Wp" and not switch:
        pawn_movement(6, 0, -2, -1, "Wp", "W")
    if piece == "Bp" and switch == True:
        pawn_movement(1, 7, 2, 1, "Bp", "B")

    #King movement
    if piece == "Wk" and not switch:
        king_movement("W", "Wk")
        
    if piece == "Bk" and switch == True:
        king_movement("B", "Bk")

    #Knight movement
    if piece == "Wn" and not switch:
        knight_movement("W", "Wn")
    if piece == "Bn" and switch == True:
        knight_movement("B", "Bn")

    #Bishop movement
    if piece == "Wb" and not switch:
        bishop_movement("W", "Wb")
    if piece == "Bb" and switch == True:
        bishop_movement("B", "Bb")

    #Rook movement
    if piece == "Wr" and not switch:
        rook_movement("W", "Wr")
    if piece == "Br" and switch == True:
        rook_movement("B", "Br")

    #Queen movement
    if piece == "Wq" and not switch:
        queen_movement("W", "Wq")
    if piece == "Bq" and switch == True:
        queen_movement("B", "Bq")

def move_piece(prev_row, prev_col, new_row, new_col, piece):
    global switch, wking_castle, bking_castle, white_win, black_win
    '''
    prev_row and prev_col: row and column of the piece being moved
    new_row and new_col: row and column of the square the piece is being moved to
    piece: the code for the piece being move that is used to reference it in code and to dictate display
    '''
    prev_square = board_buttons[prev_row][prev_col]
    new_square = board_buttons[new_row][new_col]

    #resets previous square to original colour, removes piece and command from it
    if new_square["text"] == "♚":
        white_win = True
    if new_square["text"] == "♔":
        black_win = True

    prev_square.config(text="",
                       bg="#eeeed2" if (prev_row + prev_col) % 2 == 0 else "#769656",
                       command="")

    #updates new square to have the piece, original colour and command to move it
    new_square.config(text=pieces[piece],
                      bg="#eeeed2" if (new_row + new_col) % 2 == 0 else "#769656",
                      command=lambda r=new_row, c=new_col, p=piece: piece_view(r, c, p))
    board[prev_row][prev_col] = ""
    board[new_row][new_col] = piece
    if piece == "Wk":
        wking_castle = [False, False]
    if piece == "Wr" and [prev_row, prev_col] == [7, 7]:
        wking_castle[1] = False
    if piece == "Wr" and [prev_row, prev_col] == [7, 0]:
        wking_castle[0] = False

    if piece == "Bk":
        bking_castle = [False, False]
    if piece == "Wr" and [prev_row, prev_col] == [0, 7]:
        bking_castle[1] = False                         
    if piece == "Wr" and [prev_row, prev_col] == [0, 0]:
        bking_castle[0] = False                         
    
    clear_board()
    switch = not switch
    if white_win or black_win:
        switch = "game over"
    evaluate_position()
    #flip_board()

def castle(prev_krow, prev_kcol, prev_rrow, prev_rcol, new_krow, new_kcol, new_rrow, new_rcol, kcolour, rcolour):
    global switch, wking_castle, bking_castle
    prev_ksquare = board_buttons[prev_krow][prev_kcol]
    new_ksquare = board_buttons[new_krow][new_kcol]

    prev_rsquare = board_buttons[prev_rrow][prev_rcol]
    new_rsquare = board_buttons[new_rrow][new_rcol]

    prev_ksquare.config(text="",
                        bg="#eeeed2" if (prev_krow + prev_kcol) % 2 == 0 else "#769656",
                        command="")
    prev_rsquare.config(text="",                                                        
                        bg="#eeeed2" if (prev_rrow + prev_rcol) % 2 == 0 else "#769656",
                        command="")                                                     
    new_ksquare.config(text=pieces[kcolour],                                               
                      bg="#eeeed2" if (new_krow + new_kcol) % 2 == 0 else "#769656",      
                      command=lambda r=new_krow, c=new_kcol, p=kcolour: piece_view(r, c, p))
    new_rsquare.config(text=pieces[rcolour],                                               
                      bg="#eeeed2" if (new_rrow + new_rcol) % 2 == 0 else "#769656",      
                      command=lambda r=new_rrow, c=new_rcol, p=rcolour: piece_view(r, c, p))

    board[prev_krow][prev_kcol] = ""
    board[new_krow][new_kcol] = kcolour
    board[prev_rrow][prev_rcol] = ""
    board[new_rrow][new_rcol] = rcolour

    if kcolour == "Wk":
        wking_castle = [False, False]
    else:
        bking_castle = [False, False]

    clear_board()
    switch = not switch
    evaluate_position()

def pawn_promotion(prev_row, prev_col, new_row, new_col, colour):
    global switch

    promotion_pieces = [
        colour + "q",
        colour + "r",
        colour + "b",
        colour + "n" 
    ]

    # Display the four choices on the promotion buttons
    for i in range(4):
        promote_buttons[i].config(
            text=pieces[promotion_pieces[i]],
            command=lambda p=promotion_pieces[i]: complete_promotion(prev_row, prev_col, new_row, new_col, p),
            state="normal")

def complete_promotion(prev_row, prev_col, new_row, new_col, chosen_piece):
    global switch

    # Remove pawn from its previous square
    board_buttons[prev_row][prev_col].config(
        text="",
        bg="#eeeed2" if (prev_row + prev_col) % 2 == 0 else "#769656",
        command="")

    # Place promoted piece on destination square
    board_buttons[new_row][new_col].config(
        text=pieces[chosen_piece],
        bg="#eeeed2" if (new_row + new_col) % 2 == 0 else "#769656",
        command=lambda r=new_row, c=new_col, p=chosen_piece:
            piece_view(r, c, p))

    # Update backend board
    board[prev_row][prev_col] = ""
    board[new_row][new_col] = chosen_piece

    # Hide promotion choices
    for button in promote_buttons:
        button.config(text="", command="", state="disabled")

    clear_board()
    switch = not switch
    evaluate_position()

chess_board = tk.Tk()
chess_board.title("Chess Board")
chess_board.geometry(f"{12 * square_size}x{8 * square_size}")

for col in range(4):
    frame = tk.Frame(chess_board, width=square_size, height=square_size)                                           
    frame.pack_propagate(False)                                                                                    
    frame.grid(row=0, column=8+col)                  
    square = tk.Button(frame,
                        font=("Segoe UI Symbol", int(0.7 * square_size)),
                        activebackground="#DFDFDF",
                        bg="#DFDFDF",
                        bd=0)
    square.pack(fill=tk.BOTH, expand=True)
    promote_buttons.append(square)                                                                                   

eval_display = []
for row in range(1, 7):
    frame = tk.Frame(chess_board, width=square_size, height=square_size, bg="white" if row-4 < 0 else "black")
    frame.pack_propagate(False)
    frame.grid(row=row, column=8)
    eval_display.append(frame)                       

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
evaluate_position()
chess_board.mainloop()
