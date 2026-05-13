

import pygame
import copy

pygame.init()

SQUARE_SIZE = 80
WIDTH = SQUARE_SIZE * 10 # 800
HEIGHT = SQUARE_SIZE * 9 # 720
screen = pygame.display.set_mode([WIDTH, HEIGHT])
pygame.display.set_caption('Two-Player Pygame Chess!')
font = pygame.font.Font('freesansbold.ttf', 18)
medium_font = pygame.font.Font('freesansbold.ttf', 32)
big_font = pygame.font.Font('freesansbold.ttf', 40)
timer = pygame.time.Clock()
fps = 60

# game variables and images
white_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
white_locations = [(0, 0), (1, 0), (2, 0), (3, 0), (4, 0), (5, 0), (6, 0), (7, 0),
                   (0, 1), (1, 1), (2, 1), (3, 1), (4, 1), (5, 1), (6, 1), (7, 1)]
black_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook',
                'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn', 'pawn']
black_locations = [(0, 7), (1, 7), (2, 7), (3, 7), (4, 7), (5, 7), (6, 7), (7, 7),
                   (0, 6), (1, 6), (2, 6), (3, 6), (4, 6), (5, 6), (6, 6), (7, 6)]
captured_pieces_white = []
captured_pieces_black = []
turn_step = 0
selection = 100
valid_moves = []

# load in game piece images and scale them to SQUARE_SIZE
def load_and_scale(path, size, small_size):
    img = pygame.image.load(path)
    return pygame.transform.scale(img, (size, size)), pygame.transform.scale(img, (small_size, small_size))

# Kích thước quân cờ (khoảng 80% ô vuông)
PIECE_SIZE = int(SQUARE_SIZE * 0.8)
SMALL_PIECE = int(SQUARE_SIZE * 0.45)

black_queen, black_queen_small = load_and_scale('images/black queen.png', PIECE_SIZE, SMALL_PIECE)
black_king, black_king_small = load_and_scale('images/black king.png', PIECE_SIZE, SMALL_PIECE)
black_rook, black_rook_small = load_and_scale('images/black rook.png', PIECE_SIZE, SMALL_PIECE)
black_bishop, black_bishop_small = load_and_scale('images/black bishop.png', PIECE_SIZE, SMALL_PIECE)
black_knight, black_knight_small = load_and_scale('images/black knight.png', PIECE_SIZE, SMALL_PIECE)
black_pawn, black_pawn_small = load_and_scale('images/black pawn.png', int(SQUARE_SIZE * 0.65), SMALL_PIECE)

white_queen, white_queen_small = load_and_scale('images/white queen.png', PIECE_SIZE, SMALL_PIECE)
white_king, white_king_small = load_and_scale('images/white king.png', PIECE_SIZE, SMALL_PIECE)
white_rook, white_rook_small = load_and_scale('images/white rook.png', PIECE_SIZE, SMALL_PIECE)
white_bishop, white_bishop_small = load_and_scale('images/white bishop.png', PIECE_SIZE, SMALL_PIECE)
white_knight, white_knight_small = load_and_scale('images/white knight.png', PIECE_SIZE, SMALL_PIECE)
white_pawn, white_pawn_small = load_and_scale('images/white pawn.png', int(SQUARE_SIZE * 0.65), SMALL_PIECE)

white_images = [white_pawn, white_queen, white_king, white_knight, white_rook, white_bishop]
small_white_images = [white_pawn_small, white_queen_small, white_king_small, white_knight_small,
                      white_rook_small, white_bishop_small]
black_images = [black_pawn, black_queen, black_king, black_knight, black_rook, black_bishop]
small_black_images = [black_pawn_small, black_queen_small, black_king_small, black_knight_small,
                      black_rook_small, black_bishop_small]
piece_list = ['pawn', 'queen', 'king', 'knight', 'rook', 'bishop']

counter = 0
winner = ''
game_over = False

def draw_board():
    for i in range(32):
        column = i % 4
        row = i // 4
        if row % 2 == 0:
            pygame.draw.rect(screen, 'light gray', [SQUARE_SIZE*6 - (column * SQUARE_SIZE*2), row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE])
        else:
            pygame.draw.rect(screen, 'light gray', [SQUARE_SIZE*7 - (column * SQUARE_SIZE*2), row * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE])
    
    # Thanh trạng thái dưới
    pygame.draw.rect(screen, 'gray', [0, SQUARE_SIZE*8, WIDTH, SQUARE_SIZE])
    pygame.draw.rect(screen, 'gold', [0, SQUARE_SIZE*8, WIDTH, SQUARE_SIZE], 5)
    # Thanh bên phải
    pygame.draw.rect(screen, 'gold', [SQUARE_SIZE*8, 0, SQUARE_SIZE*2, HEIGHT], 5)
    
    status_text = ['White: Select Piece', 'White: Select Dest',
                   'Black: Select Piece', 'Black: Select Dest']
    screen.blit(big_font.render(status_text[turn_step], True, 'black'), (15, SQUARE_SIZE*8 + 20))
    
    for i in range(9):
        pygame.draw.line(screen, 'black', (0, SQUARE_SIZE * i), (SQUARE_SIZE*8, SQUARE_SIZE * i), 2)
        pygame.draw.line(screen, 'black', (SQUARE_SIZE * i, 0), (SQUARE_SIZE * i, SQUARE_SIZE*8), 2)
    screen.blit(medium_font.render('EXIT', True, 'black'), (SQUARE_SIZE*8 + 40, SQUARE_SIZE*8 + 25))

def draw_pieces():
    for i in range(len(white_pieces)):
        index = piece_list.index(white_pieces[i])
        offset = 10 if white_pieces[i] != 'pawn' else 18
        screen.blit(white_images[index], (white_locations[i][0] * SQUARE_SIZE + offset, white_locations[i][1] * SQUARE_SIZE + 10))
        if turn_step < 2 and selection == i:
            pygame.draw.rect(screen, 'red', [white_locations[i][0] * SQUARE_SIZE, white_locations[i][1] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE], 2)

    for i in range(len(black_pieces)):
        index = piece_list.index(black_pieces[i])
        offset = 10 if black_pieces[i] != 'pawn' else 18
        screen.blit(black_images[index], (black_locations[i][0] * SQUARE_SIZE + offset, black_locations[i][1] * SQUARE_SIZE + 10))
        if turn_step >= 2 and selection == i:
            pygame.draw.rect(screen, 'blue', [black_locations[i][0] * SQUARE_SIZE, black_locations[i][1] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE], 2)

# def check_options(pieces, locations, turn):
#     moves_list = []
#     all_moves_list = []
#     for i in range((len(pieces))):
#         location = locations[i]
#         piece = pieces[i]
#         if piece == 'pawn': moves_list = check_pawn(location, turn)
#         elif piece == 'rook': moves_list = check_rook(location, turn)
#         elif piece == 'knight': moves_list = check_knight(location, turn)
#         elif piece == 'bishop': moves_list = check_bishop(location, turn)
#         elif piece == 'queen': moves_list = check_queen(location, turn)
#         elif piece == 'king': moves_list = check_king(location, turn)
#         all_moves_list.append(moves_list)
#     return all_moves_list

def is_square_attacked(square, color_of_king, w_locs, w_pieces, b_locs, b_pieces):
    # Lấy danh sách các nước đi "tấn công" của đối thủ
    if color_of_king == 'white':
        # Để tránh đệ quy vô hạn, chúng ta gọi các hàm check_... cơ bản
        enemy_moves = check_options(b_pieces, b_locs, 'black', check_for_check=False)
    else:
        enemy_moves = check_options(w_pieces, w_locs, 'white', check_for_check=False)
    
    # Gom tất cả các nước đi của đối thủ vào 1 danh sách phẳng
    flattened_enemy_moves = [move for sublist in enemy_moves for move in sublist]
    
    return square in flattened_enemy_moves

import copy

def check_options(pieces, locations, turn, check_for_check=True):
    moves_list = []
    all_moves_list = []
    
    for i in range(len(pieces)):
        location = locations[i]
        piece = pieces[i]
        if piece == 'pawn': moves = check_pawn(location, turn)
        elif piece == 'rook': moves = check_rook(location, turn)
        elif piece == 'knight': moves = check_knight(location, turn)
        elif piece == 'bishop': moves = check_bishop(location, turn)
        elif piece == 'queen': moves = check_queen(location, turn)
        elif piece == 'king': moves = check_king(location, turn)
        
        # --- PHẦN QUAN TRỌNG: Lọc nước đi gây chiếu Vua ---
        if check_for_check:
            valid_moves = []
            for move in moves:
                # 1. Giả lập nước đi
                tmp_w_locs = list(white_locations)
                tmp_b_locs = list(black_locations)
                tmp_w_pieces = list(white_pieces)
                tmp_b_pieces = list(black_pieces)
                
                if turn == 'white':
                    tmp_w_locs[i] = move
                    if move in tmp_b_locs:
                        idx = tmp_b_locs.index(move)
                        tmp_b_locs.pop(idx)
                        tmp_b_pieces.pop(idx)
                else:
                    tmp_b_locs[i] = move
                    if move in tmp_w_locs:
                        idx = tmp_w_locs.index(move)
                        tmp_w_locs.pop(idx)
                        tmp_w_pieces.pop(idx)
                
                # 2. Tìm vị trí quân Vua sau khi đi thử
                king_name = 'king'
                if turn == 'white' and king_name in tmp_w_pieces:
                    king_idx = tmp_w_pieces.index(king_name)
                    king_pos = tmp_w_locs[king_idx]
                    # Nếu sau khi đi, Vua KHÔNG bị tấn công thì mới là nước đi hợp lệ
                    if not is_square_attacked(king_pos, 'white', tmp_w_locs, tmp_w_pieces, tmp_b_locs, tmp_b_pieces):
                        valid_moves.append(move)
                elif turn == 'black' and king_name in tmp_b_pieces:
                    king_idx = tmp_b_pieces.index(king_name)
                    king_pos = tmp_b_locs[king_idx]
                    if not is_square_attacked(king_pos, 'black', tmp_w_locs, tmp_w_pieces, tmp_b_locs, tmp_b_pieces):
                        valid_moves.append(move)
            all_moves_list.append(valid_moves)
        else:
            all_moves_list.append(moves)
            
    return all_moves_list

def check_king(position, color):
    moves_list = []
    friends_list = white_locations if color == 'white' else black_locations
    targets = [(1, 0), (1, 1), (1, -1), (-1, 0), (-1, 1), (-1, -1), (0, 1), (0, -1)]
    for i in range(8):
        target = (position[0] + targets[i][0], position[1] + targets[i][1])
        if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
            moves_list.append(target)
    return moves_list

def check_queen(position, color):
    return check_bishop(position, color) + check_rook(position, color)

def check_bishop(position, color):
    moves_list = []
    enemies_list = black_locations if color == 'white' else white_locations
    friends_list = white_locations if color == 'white' else black_locations
    for i in range(4):
        path = True
        chain = 1
        x, y = [(1, -1), (-1, -1), (1, 1), (-1, 1)][i]
        while path:
            target = (position[0] + (chain * x), position[1] + (chain * y))
            if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                moves_list.append(target)
                if target in enemies_list: path = False
                chain += 1
            else: path = False
    return moves_list

def check_rook(position, color):
    moves_list = []
    enemies_list = black_locations if color == 'white' else white_locations
    friends_list = white_locations if color == 'white' else black_locations
    for i in range(4):
        path = True
        chain = 1
        x, y = [(0, 1), (0, -1), (1, 0), (-1, 0)][i]
        while path:
            target = (position[0] + (chain * x), position[1] + (chain * y))
            if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
                moves_list.append(target)
                if target in enemies_list: path = False
                chain += 1
            else: path = False
    return moves_list

def check_pawn(position, color):
    moves_list = []
    if color == 'white':
        # --- Di chuyển thẳng ---
        if (position[0], position[1] + 1) not in white_locations and \
           (position[0], position[1] + 1) not in black_locations and position[1] < 7:
            moves_list.append((position[0], position[1] + 1))
            # Bước đôi từ hàng khởi đầu
            if (position[0], position[1] + 2) not in white_locations and \
               (position[0], position[1] + 2) not in black_locations and position[1] == 1:
                moves_list.append((position[0], position[1] + 2))
        
        # --- Ăn quân (ô tấn công) ---
        # Kiểm tra chéo phải
        if (position[0] + 1, position[1] + 1) in black_locations:
            moves_list.append((position[0] + 1, position[1] + 1))
        # Kiểm tra chéo trái
        if (position[0] - 1, position[1] + 1) in black_locations:
            moves_list.append((position[0] - 1, position[1] + 1))

    else: # Quân đen
        # --- Di chuyển thẳng ---
        if (position[0], position[1] - 1) not in white_locations and \
           (position[0], position[1] - 1) not in black_locations and position[1] > 0:
            moves_list.append((position[0], position[1] - 1))
            # Bước đôi
            if (position[0], position[1] - 2) not in white_locations and \
               (position[0], position[1] - 2) not in black_locations and position[1] == 6:
                moves_list.append((position[0], position[1] - 2))
        
        # --- Ăn quân (ô tấn công) ---
        if (position[0] + 1, position[1] - 1) in white_locations:
            moves_list.append((position[0] + 1, position[1] - 1))
        if (position[0] - 1, position[1] - 1) in white_locations:
            moves_list.append((position[0] - 1, position[1] - 1))

    return moves_list

def check_knight(position, color):
    moves_list = []
    friends_list = white_locations if color == 'white' else black_locations
    targets = [(1, 2), (1, -2), (2, 1), (2, -1), (-1, 2), (-1, -2), (-2, 1), (-2, -1)]
    for i in range(8):
        target = (position[0] + targets[i][0], position[1] + targets[i][1])
        if target not in friends_list and 0 <= target[0] <= 7 and 0 <= target[1] <= 7:
            moves_list.append(target)
    return moves_list

def check_valid_moves():
    options_list = white_options if turn_step < 2 else black_options
    return options_list[selection]

def draw_valid(moves):
    color = 'red' if turn_step < 2 else 'blue'
    for move in moves:
        pygame.draw.circle(screen, color, (move[0] * SQUARE_SIZE + SQUARE_SIZE//2, move[1] * SQUARE_SIZE + SQUARE_SIZE//2), 5)

def draw_captured():
    for i, piece in enumerate(captured_pieces_white):
        index = piece_list.index(piece)
        screen.blit(small_black_images[index], (SQUARE_SIZE*8 + 25, 5 + 45 * i))
    for i, piece in enumerate(captured_pieces_black):
        index = piece_list.index(piece)
        screen.blit(small_white_images[index], (SQUARE_SIZE*9 + 5, 5 + 45 * i))

def draw_check():
    if turn_step < 2:
        if 'king' in white_pieces:
            king_idx = white_pieces.index('king')
            king_loc = white_locations[king_idx]
            for moves in black_options:
                if king_loc in moves and counter < 15:
                    pygame.draw.rect(screen, 'dark red', [king_loc[0] * SQUARE_SIZE, king_loc[1] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE], 5)
    else:
        if 'king' in black_pieces:
            king_idx = black_pieces.index('king')
            king_loc = black_locations[king_idx]
            for moves in white_options:
                if king_loc in moves and counter < 15:
                    pygame.draw.rect(screen, 'dark blue', [king_loc[0] * SQUARE_SIZE, king_loc[1] * SQUARE_SIZE, SQUARE_SIZE, SQUARE_SIZE], 5)

def draw_game_over():
    pygame.draw.rect(screen, 'black', [SQUARE_SIZE*2, SQUARE_SIZE*2, SQUARE_SIZE*4, SQUARE_SIZE*1.5])
    screen.blit(font.render(f'{winner.upper()} won!', True, 'white'), (SQUARE_SIZE*2 + 10, SQUARE_SIZE*2 + 10))
    screen.blit(font.render(f'Press ENTER to Restart', True, 'white'), (SQUARE_SIZE*2 + 10, SQUARE_SIZE*2 + 50))

import random

def generate_chess960_lineup():
    """Tạo một dãy quân cờ 960 hợp lệ."""
    lineup = [None] * 8
    
    # 1. Đặt Tượng ở ô trắng (lẻ) và ô đen (chẵn)
    white_bishop_pos = random.choice([1, 3, 5, 7])
    lineup[white_bishop_pos] = 'bishop'
    black_bishop_pos = random.choice([0, 2, 4, 6])
    lineup[black_bishop_pos] = 'bishop'
    
    # 2. Đặt Hậu vào một ô trống
    empty_slots = [i for i, x in enumerate(lineup) if x is None]
    queen_pos = random.choice(empty_slots)
    lineup[queen_pos] = 'queen'
    
    # 3. Đặt 2 Mã vào các ô trống còn lại
    empty_slots = [i for i, x in enumerate(lineup) if x is None]
    knight_positions = random.sample(empty_slots, 2)
    for pos in knight_positions:
        lineup[pos] = 'knight'
    
    # 4. Ba ô cuối cùng dành cho Xe - Vua - Xe (theo đúng thứ tự này)
    empty_slots = [i for i, x in enumerate(lineup) if x is None]
    lineup[empty_slots[0]] = 'rook'
    lineup[empty_slots[1]] = 'king'
    lineup[empty_slots[2]] = 'rook'
    
    return lineup

# Khởi tạo danh sách quân cờ mới
back_rank_960 = generate_chess960_lineup()

white_pieces = back_rank_960 + ['pawn'] * 8
black_pieces = back_rank_960 + ['pawn'] * 8

white_locations = [(i, 0) for i in range(8)] + [(i, 1) for i in range(8)]
black_locations = [(i, 7) for i in range(8)] + [(i, 6) for i in range(8)]

# main game loop
black_options = check_options(black_pieces, black_locations, 'black')
white_options = check_options(white_pieces, white_locations, 'white')
run = True

# Bảng giá trị để bot đánh giá (Pawn: 1, Knight: 3, Bishop: 3, Rook: 5, Queen: 9, King: 100)
values = {'pawn': 1, 'knight': 3, 'bishop': 3, 'rook': 5, 'queen': 9, 'king': 100}

def make_ai_move():
    global white_locations, white_pieces, captured_pieces_white, turn_step, selection, valid_moves, black_pieces, black_locations, winner, black_options, white_options
    
    all_possible_moves = [] # Danh sách: (chỉ số quân cờ, nước đi mục tiêu, điểm số)
    
    for i in range(len(white_pieces)):
        piece = white_pieces[i]
        moves = white_options[i]
        for move in moves:
            score = 0
            # Nếu nước đi này ăn được quân đen
            if move in black_locations:
                black_piece_idx = black_locations.index(move)
                captured_piece = black_pieces[black_piece_idx]
                score = values.get(captured_piece, 0)
            
            all_possible_moves.append((i, move, score))

    if not all_possible_moves:
        return # Không có nước đi nào (có thể là chiếu bí hoặc hòa)

    # Tìm điểm số cao nhất
    max_score = max(move[2] for move in all_possible_moves)
    # Lọc ra các nước đi có điểm cao nhất (để nếu có nhiều nước bằng điểm thì chọn ngẫu nhiên)
    best_moves = [m for m in all_possible_moves if m[2] == max_score]
    
    # Chọn ngẫu nhiên một trong các nước đi tốt nhất
    chosen_piece_idx, chosen_move, _ = random.choice(best_moves)

    # Thực hiện di chuyển
    white_locations[chosen_piece_idx] = chosen_move
    if chosen_move in black_locations:
        black_piece_idx = black_locations.index(chosen_move)
        captured_pieces_white.append(black_pieces[black_piece_idx])
        if black_pieces[black_piece_idx] == 'king':
            winner = 'white'
        black_pieces.pop(black_piece_idx)
        black_locations.pop(black_piece_idx)

    # Cập nhật trạng thái sau khi đi
    black_options = check_options(black_pieces, black_locations, 'black')
    white_options = check_options(white_pieces, white_locations, 'white')
    turn_step = 2
    selection = 100
    valid_moves = []

# Bổ sung giá trị vị trí (Piece-Square Tables) - Ví dụ cho quân Tốt
# Càng tiến về phía trước (hàng cao hơn với quân trắng) điểm càng cao
pawn_eval_white = [
    [0,  0,  0,  0,  0,  0,  0,  0],
    [5, 10, 10, -20, -20, 10, 10,  5],
    [5, -5, -10,  0,  0, -10, -5,  5],
    [0,  0,  0, 20, 20,  0,  0,  0],
    [5,  5, 10, 25, 25, 10,  5,  5],
    [10, 10, 20, 30, 30, 20, 10, 10],
    [50, 50, 50, 50, 50, 50, 50, 50],
    [0,  0,  0,  0,  0,  0,  0,  0]
]

def evaluate_board(w_pieces, w_locs, b_pieces, b_locs):
    score = 0
    for i in range(len(w_pieces)):
        score += values[w_pieces[i]] * 10
        # Thêm điểm vị trí nếu là tốt (tùy chọn cho các quân khác)
        if w_pieces[i] == 'pawn':
            score += pawn_eval_white[w_locs[i][1]][w_locs[i][0]]
            
    for i in range(len(b_pieces)):
        score -= values[b_pieces[i]] * 10
    return score

import copy

def minimax(w_locs, w_pieces, b_locs, b_pieces, depth, alpha, beta, maximizing_player):
    if depth == 0 or winner != '':
        return evaluate_board(w_pieces, w_locs, b_pieces, b_locs), None

    if maximizing_player: # Lượt của Bot (Trắng)
        max_eval = -float('inf')
        best_move = None
        
        # Lấy tất cả nước đi có thể của trắng
        w_options = check_options(w_pieces, w_locs, 'white')
        
        for i in range(len(w_pieces)):
            for move in w_options[i]:
                # Giả lập di chuyển
                temp_w_locs = copy.deepcopy(w_locs)
                temp_b_locs = copy.deepcopy(b_locs)
                temp_b_pieces = copy.deepcopy(b_pieces)
                
                temp_w_locs[i] = move
                if move in temp_b_locs:
                    idx = temp_b_locs.index(move)
                    temp_b_locs.pop(idx)
                    temp_b_pieces.pop(idx)
                
                eval, _ = minimax(temp_w_locs, w_pieces, temp_b_locs, temp_b_pieces, depth - 1, alpha, beta, False)
                
                if eval > max_eval:
                    max_eval = eval
                    best_move = (i, move)
                alpha = max(alpha, eval)
                if beta <= alpha:
                    break
        return max_eval, best_move

    else: # Lượt của người chơi (Đen)
        min_eval = float('inf')
        best_move = None
        b_options = check_options(b_pieces, b_locs, 'black')
        
        for i in range(len(b_pieces)):
            for move in b_options[i]:
                temp_w_locs = copy.deepcopy(w_locs)
                temp_b_locs = copy.deepcopy(b_locs)
                temp_w_pieces = copy.deepcopy(w_pieces)
                
                temp_b_locs[i] = move
                if move in temp_w_locs:
                    idx = temp_w_locs.index(move)
                    temp_w_locs.pop(idx)
                    temp_w_pieces.pop(idx)
                
                eval, _ = minimax(temp_w_locs, temp_w_pieces, temp_b_locs, b_pieces, depth - 1, alpha, beta, True)
                
                if eval < min_eval:
                    min_eval = eval
                    best_move = (i, move)
                beta = min(beta, eval)
                if beta <= alpha:
                    break
        return min_eval, best_move

def make_ai_move_advanced():
    global white_locations, white_pieces, captured_pieces_white, turn_step, selection, valid_moves, black_pieces, black_locations, winner, black_options, white_options
    
    # Độ sâu = 3 là khá thông minh nhưng sẽ hơi chậm một chút trên Python
    _, move_data = minimax(white_locations, white_pieces, black_locations, black_pieces, 3, -float('inf'), float('inf'), True)
    
    if move_data:
        idx, chosen_move = move_data
        # Thực hiện nước đi y hệt như logic cũ
        white_locations[idx] = chosen_move
        if chosen_move in black_locations:
            black_piece_idx = black_locations.index(chosen_move)
            captured_pieces_white.append(black_pieces[black_piece_idx])
            if black_pieces[black_piece_idx] == 'king': winner = 'white'
            black_pieces.pop(black_piece_idx)
            black_locations.pop(black_piece_idx)
        
        # Cập nhật lại options
        black_options = check_options(black_pieces, black_locations, 'black')
        white_options = check_options(white_pieces, white_locations, 'white')
        turn_step, selection = 2, 100

while run:
    timer.tick(fps)
    counter = (counter + 1) % 30
    screen.fill('dark gray')
    draw_board()
    draw_pieces()
    draw_captured()
    draw_check()
    if selection != 100:
        valid_moves = check_valid_moves()
        draw_valid(valid_moves)

    if turn_step < 2 and not game_over:
        pygame.display.flip() 
        pygame.time.delay(500) 
        make_ai_move_advanced()
        
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            run = False
        if event.type == pygame.MOUSEBUTTONDOWN and event.button == 1 and not game_over:
            x_coord = event.pos[0] // SQUARE_SIZE
            y_coord = event.pos[1] // SQUARE_SIZE
            click_coords = (x_coord, y_coord)
            
            # Xử lý lượt đi trắng
            if turn_step <= 1:
                if click_coords == (8, 8) or click_coords == (9, 8): winner = 'black'
                if click_coords in white_locations:
                    selection = white_locations.index(click_coords)
                    if turn_step == 0: turn_step = 1
                if click_coords in valid_moves and selection != 100:
                    white_locations[selection] = click_coords
                    if click_coords in black_locations:
                        black_piece = black_locations.index(click_coords)
                        captured_pieces_white.append(black_pieces[black_piece])
                        if black_pieces[black_piece] == 'king': winner = 'white'
                        black_pieces.pop(black_piece); black_locations.pop(black_piece)
                    black_options = check_options(black_pieces, black_locations, 'black')
                    white_options = check_options(white_pieces, white_locations, 'white')
                    turn_step, selection, valid_moves = 2, 100, []
            
            # Xử lý lượt đi đen
            elif turn_step > 1:
                if click_coords == (8, 8) or click_coords == (9, 8): winner = 'white'
                if click_coords in black_locations:
                    selection = black_locations.index(click_coords)
                    if turn_step == 2: turn_step = 3
                if click_coords in valid_moves and selection != 100:
                    black_locations[selection] = click_coords
                    if click_coords in white_locations:
                        white_piece = white_locations.index(click_coords)
                        captured_pieces_black.append(white_pieces[white_piece])
                        if white_pieces[white_piece] == 'king': winner = 'black'
                        white_pieces.pop(white_piece); white_locations.pop(white_piece)
                    black_options = check_options(black_pieces, black_locations, 'black')
                    white_options = check_options(white_pieces, white_locations, 'white')
                    turn_step, selection, valid_moves = 0, 100, []

        if event.type == pygame.KEYDOWN and game_over:
            if event.key == pygame.K_RETURN:
                game_over, winner = False, ''
                white_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook'] + ['pawn']*8
                white_locations = [(i, 0) for i in range(8)] + [(i, 1) for i in range(8)]
                black_pieces = ['rook', 'knight', 'bishop', 'king', 'queen', 'bishop', 'knight', 'rook'] + ['pawn']*8
                black_locations = [(i, 7) for i in range(8)] + [(i, 6) for i in range(8)]
                captured_pieces_white, captured_pieces_black = [], []
                turn_step, selection, valid_moves = 0, 100, []
                black_options = check_options(black_pieces, black_locations, 'black')
                white_options = check_options(white_pieces, white_locations, 'white')

    if winner != '':
        game_over = True
        draw_game_over()
    pygame.display.flip()
pygame.quit()