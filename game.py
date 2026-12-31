import io
import re
import pygame
from pathlib import Path

KNIGHT_JUMPS = ((1, 2), (-1, 2), (-1, -2), (1, -2), (2, 1), (2, -1), (-2, 1), (-2, -1))

KING_MOVES = ((1,1), (1, 0), (0, 1), (-1, 1), (1, -1), (-1, -1), (-1, 0), (0,-1))

pygame.init()

BASE = Path(__file__).parent
SQ = 80  # 640 / 8

screen = pygame.display.set_mode((640, 640))
board_img = pygame.image.load(BASE / "images" / "chess-board-brown.svg")
board_img = pygame.transform.smoothscale(board_img, (640, 640))

def load_svg(path, size):
    """Render a 45x45 piece SVG sharply at size x size pixels."""
    svg = path.read_text(encoding="utf-8")
    root = re.search(r"<svg\b[^>]*>", svg)
    if root is None:
        raise ValueError(f"{path} is not an SVG file")
    body = svg[root.end():svg.rindex("</svg>")]
    # pygame's SVG renderer ignores viewBox scaling, so scale the drawing in a group.
    scaled = (f'<svg xmlns="http://www.w3.org/2000/svg" width="{size}" height="{size}">'
              f'<g transform="scale({size / 45})">{body}</g></svg>')
    return pygame.image.load(io.BytesIO(scaled.encode("utf-8")), "piece.svg")

PIECES = {}
for color in "ld":
    for p in "kqrbnp":
        name = p + color                                   # e.g. "rd"
        path = BASE / "images" / f"Chess_{name}t45.svg"
        PIECES[name] = load_svg(path, SQ)

running = True
clock = pygame.time.Clock() 

BOARD = [["rd", "nd", "bd", "qd", "kd", "bd","nd", "rd"],
         ["pd", "pd", "pd", "pd", "pd", "pd", "pd", "pd"],
         [""] * 8,
         [""] * 8,
         [""] * 8,
         [""] * 8,
         ["pl", "pl", "pl", "pl", "pl", "pl", "pl", "pl"],
         ["rl", "nl", "bl", "ql", "kl", "bl", "nl", "rl"]
         ]

king_position = [(7, 5), (0, 5)]

king_check = [False, False] #white then black

def draw_board():
    screen.fill((0, 0, 0))
    screen.blit(board_img, (0, 0))
    clock.tick(60) 
    screen.blit(board_img, (0, 0))
    for row_index in range(len(BOARD)):
        for column_index in range(len(BOARD[row_index])):
            piece = BOARD[column_index][row_index]
            if piece != "":
                screen.blit(PIECES[piece], (SQ * row_index, SQ * column_index))

    pygame.display.flip()
            
    return None
is_piece_selected = False
piece_selected = ""
place_piece_selected = (0, 0)
turn = "l" #zwart = d
other_turn = "d"



def update_turn():
    global turn, other_turn
    if turn == "l":
        turn = "d"
        other_turn = "l"
    else:
        turn = "l"
        other_turn = "d"

    return None


def on_board(r, c):
    return 0 <= r < 8 and 0 <= c < 8

def get_moves_rook(row_index, column_index, piece):
    moves = []
    for row in range(1, 8 - row_index):   
        r = row_index + row
        if on_board(r,column_index):
            if (BOARD[r][column_index] == ""):
                moves.append((r, column_index))
            elif BOARD[r][column_index][1] == piece[1]:
                break
            elif BOARD[r][column_index][1] != piece[1]:
                moves.append((r, column_index))
                break
            
        else:
            break

    for row in range(1, row_index + 1):   
        r = row_index - row
        if on_board(r,column_index):
            if (BOARD[r][column_index] == ""):
                moves.append((r, column_index))

            elif BOARD[r][column_index][1] == piece[1]:
                break
            elif BOARD[r][column_index][1] != piece[1]:
                moves.append((r, column_index))
                break
            

        else:
            break
    
    for col in range(1,  8 - column_index):
        c = column_index + col
        if on_board(row_index,c):
            if (BOARD[row_index][c] == ""):
                moves.append((row_index, c))

            elif BOARD[row_index][c][1] == piece[1]:
                break
            elif BOARD[row_index][c][1] != piece[1]:
                moves.append((row_index, c))
                break
            
        else:
            break
    
    for col in range(1, column_index + 1):
        c = column_index - col
        if on_board(row_index,c):
            if (BOARD[row_index][c] == ""):
                moves.append((row_index, c))

            elif BOARD[row_index][c][1] == piece[1]:
                break
            elif BOARD[row_index][c][1] != piece[1]:
                moves.append((row_index, c))
                break
            
            
        else:
            break

    return moves

def get_moves_bishop(row_index, column_index, piece):
    moves = []

    for i in range(1, len(BOARD)):
        c = column_index + i
        r = row_index + i
        if on_board(r,c):
            if (BOARD[r][c] == ""):
                moves.append((r, c))

            elif BOARD[r][c][1] == piece[1]:
                break
            elif BOARD[r][c][1] != piece[1]:
                moves.append((r, c))
                break
            
        else:
            break

    for i in range(1, len(BOARD)):
        c = column_index - i
        r = row_index + i
        if on_board(r,c):
            if (BOARD[r][c] == ""):
                moves.append((r, c))

            elif BOARD[r][c][1] == piece[1]:
                break
            elif BOARD[r][c][1] != piece[1]:
                moves.append((r, c))
                break
            
            
        else:
            break


    for i in range(1, len(BOARD)):
        c = column_index + i
        r = row_index - i
        if on_board(r,c):

            if (BOARD[r][c] == ""):
                moves.append((r, c))
            elif BOARD[r][c][1] == piece[1]:
                break
            elif BOARD[r][c][1] != piece[1]:
                moves.append((r, c))
                break
            
            
        else:
            break


    for i in range(1, len(BOARD)):
        c = column_index - i
        r = row_index - i
        if on_board(r,c):
            if (BOARD[r][c] == ""):
                moves.append((r, c))
            elif BOARD[r][c][1] == piece[1]:
                break
            elif BOARD[r][c][1] != piece[1]:
                moves.append((r, c))
                break
            
        else:
            break
    return moves

def get_moves_pawn(row_index, column_index, piece):
    moves = []
    if piece[1] == "l":
        #rechtdoor
        if row_index != 0:
            if BOARD[row_index - 1][column_index] == "":
                moves.append((row_index - 1,column_index))
                            
            if row_index == 6 and BOARD[row_index - 2][column_index] == "":
                moves.append((row_index - 2,column_index))
                            
        #diagonaal nemen

        if (
            on_board(row_index - 1, column_index - 1) 
            and BOARD[row_index - 1][column_index - 1] != ""  
            and BOARD[row_index-1][column_index - 1][1] != piece[1]
            ):
                            
                moves.append((row_index - 1,column_index-1))

        if (
            on_board(row_index - 1, column_index + 1) 
            and BOARD[row_index - 1][column_index + 1] != ""
            and  BOARD[row_index-1][column_index + 1][1] != piece[1]
            ):
                moves.append((row_index - 1,column_index+1))
                            
    else:
        if row_index != 7:
            if BOARD[row_index + 1][column_index] == "":
                moves.append((row_index + 1,column_index))
                                                    
            if row_index == 1 and BOARD[row_index + 2][column_index] == "":
                moves.append((row_index + 2,column_index))
                                                    
            #diagonaal nemen
                        
            if (on_board(row_index + 1, column_index - 1) 
                and BOARD[row_index + 1][column_index - 1] != ""
                and BOARD[row_index+1][column_index - 1][1] != piece[1]
                ):
                moves.append((row_index + 1,column_index-1))
                        
            if (on_board(row_index + 1, column_index + 1) 
                and BOARD[row_index + 1][column_index + 1] != ""
                and  BOARD[row_index+1][column_index + 1][1] != piece[1]
                ):
                moves.append((row_index + 1,column_index+1))

                    

    return moves

def get_moves_king(row_index, column_index, piece):
    if piece[1] == "l":
        king_position[0] = (row_index, column_index)

    elif piece[1] == "d":
        king_position[1] = (row_index, column_index)

    moves = []
    for dr, dc in KING_MOVES:
        r, c = row_index + dr, column_index + dc
        if on_board(r, c) and (BOARD[r][c] == "" or BOARD[r][c][1] != piece[1]):
            moves.append((r, c))

    return moves

def get_possible_moves(color):
    global KNIGHT_JUMPS, king_position
    possible_moves = dict()
    for row_index in range(len(BOARD)):
        for column_index in range(len(BOARD[row_index])):

            piece = BOARD[row_index][column_index]
            if piece != "" and piece[1] == color:

                if piece[0] == "n":
                    moves = []
                    for dr, dc in KNIGHT_JUMPS:
                        r, c = row_index + dr, column_index + dc
                        if on_board(r, c) and (BOARD[r][c] == "" or BOARD[r][c][1] != piece[1]):
                            moves.append((r, c))
                    possible_moves[(row_index, column_index)] = moves

                elif piece[0] == "k":
                            possible_moves[(row_index, column_index)] = get_moves_king(row_index, column_index, piece)

                elif piece[0] == "r":

                    possible_moves[(row_index, column_index)] = get_moves_rook(row_index, column_index, piece)

                elif piece[0] == "b":
                    possible_moves[(row_index, column_index)] = get_moves_bishop(row_index, column_index, piece)

                elif piece[0] == "q":
                    possible_moves[(row_index, column_index)] = get_moves_rook(row_index, column_index, piece) + get_moves_bishop(row_index, column_index, piece)
                
                elif piece[0] == "p":
                    possible_moves[(row_index, column_index)] = get_moves_pawn(row_index, column_index, piece)


    return possible_moves

def pawn_promotion(row, col):
    return (row == 0 or row == 7) and piece_selected[0] == "p"

def legal_king_moves():
    global turn, other_turn
    possible_moves = get_possible_moves(other_turn)
    if turn == "l":
        king_moves = get_moves_king(king_position[0][0], king_position[0][1], "kl")
    else:

        king_moves = get_moves_king(king_position[1][0], king_position[1][1], "kd")
    for piece in possible_moves:
        if BOARD[piece[0]][piece[1]][1] != turn:
            for place in possible_moves[piece]:
                
                if place in king_moves:
                    king_moves.remove(place)
    return king_moves


def move_piece(row, col):
    global is_piece_selected, place_piece_selected, piece_selected, possible_moves

    possible_moves = get_possible_moves(turn)
    
    if possible_moves[place_piece_selected] == None or (row, col) not in possible_moves[place_piece_selected]:
        return None

    
    if piece_selected[0] == "k":
        king_moves = legal_king_moves()
        if (row,col) not in king_moves:
            return None
            


    #checken pawn promotion
    if pawn_promotion(row, col):
        BOARD[row][col] = "q"+ piece_selected[1]
        is_piece_selected = False
        BOARD[place_piece_selected[0]][place_piece_selected[1]] = ""
        update_turn()
        possible_moves = get_possible_moves(turn)

    
    
    BOARD[row][col] = piece_selected

    BOARD[place_piece_selected[0]][place_piece_selected[1]] = ""
    
    is_piece_selected = False

    
    possible_moves = get_possible_moves(turn)
    update_turn()
    

    return None


while running:
    draw_board()
    for event in pygame.event.get():
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1:
            x, y = event.pos
            col = x // SQ
            row = y // SQ

            if is_piece_selected and piece_selected != "":
                if BOARD[row][col] != piece_selected:
                    move_piece(row, col)
                    
                
            if BOARD[row][col] != "" and BOARD[row][col][1] == turn:
                piece_selected = BOARD[row][col]
                place_piece_selected = (row, col) 
                is_piece_selected = True
                
        if event.type == pygame.QUIT:
            running = False  


pygame.quit()