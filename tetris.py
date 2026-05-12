import pygame
import random
import sys
from enum import Enum

# Inicializar Pygame
pygame.init()

# Constantes
SCREEN_WIDTH = 400
SCREEN_HEIGHT = 600
GRID_WIDTH = 10
GRID_HEIGHT = 20
BLOCK_SIZE = 30
FPS = 60

# Cores
BLACK = (0, 0, 0)
WHITE = (255, 255, 255)
GRAY = (128, 128, 128)
RED = (255, 0, 0)
CYAN = (0, 255, 255)
BLUE = (0, 0, 255)
YELLOW = (255, 255, 0)
PURPLE = (128, 0, 128)
GREEN = (0, 255, 0)
ORANGE = (255, 165, 0)

# Tipos de peças de Tetris
class PieceType(Enum):
    I = 0
    O = 1
    T = 2
    S = 3
    Z = 4
    J = 5
    L = 6

# Definições das peças (em formato de matriz)
PIECES = {
    PieceType.I: [
        [[1, 1, 1, 1]],
        [[1], [1], [1], [1]]
    ],
    PieceType.O: [
        [[1, 1], [1, 1]]
    ],
    PieceType.T: [
        [[0, 1, 0], [1, 1, 1]],
        [[1, 0], [1, 1], [1, 0]],
        [[1, 1, 1], [0, 1, 0]],
        [[0, 1], [1, 1], [0, 1]]
    ],
    PieceType.S: [
        [[0, 1, 1], [1, 1, 0]],
        [[1, 0], [1, 1], [0, 1]]
    ],
    PieceType.Z: [
        [[1, 1, 0], [0, 1, 1]],
        [[0, 1], [1, 1], [1, 0]]
    ],
    PieceType.J: [
        [[1, 0, 0], [1, 1, 1]],
        [[1, 1], [1, 0], [1, 0]],
        [[1, 1, 1], [0, 0, 1]],
        [[1, 0], [1, 0], [1, 1]]
    ],
    PieceType.L: [
        [[0, 0, 1], [1, 1, 1]],
        [[1, 0], [1, 0], [1, 1]],
        [[1, 1, 1], [1, 0, 0]],
        [[1, 1], [0, 1], [0, 1]]
    ]
}

# Cores das peças
PIECE_COLORS = {
    PieceType.I: CYAN,
    PieceType.O: YELLOW,
    PieceType.T: PURPLE,
    PieceType.S: GREEN,
    PieceType.Z: RED,
    PieceType.J: BLUE,
    PieceType.L: ORANGE
}

class Piece:
    def __init__(self, piece_type):
        self.piece_type = piece_type
        self.rotation = 0
        self.x = GRID_WIDTH // 2 - 1
        self.y = 0
        self.color = PIECE_COLORS[piece_type]
    
    def get_shape(self):
        shapes = PIECES[self.piece_type]
        return shapes[self.rotation % len(shapes)]
    
    def rotate(self):
        self.rotation = (self.rotation + 1) % len(PIECES[self.piece_type])
    
    def get_blocks(self):
        shape = self.get_shape()
        blocks = []
        for y, row in enumerate(shape):
            for x, cell in enumerate(row):
                if cell:
                    blocks.append((self.x + x, self.y + y))
        return blocks

class TetrisGame:
    def __init__(self):
        self.board = [[0 for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
        self.current_piece = Piece(random.choice(list(PieceType)))
        self.next_piece = Piece(random.choice(list(PieceType)))
        self.score = 0
        self.level = 1
        self.lines_cleared = 0
        self.game_over = False
        self.fall_time = 0
        self.fall_speed = 0.5
        self.piece_colors_board = [[BLACK for _ in range(GRID_WIDTH)] for _ in range(GRID_HEIGHT)]
    
    def can_place(self, piece, x, y):
        shape = piece.get_shape()
        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell:
                    board_x = x + col_idx
                    board_y = y + row_idx
                    
                    if board_x < 0 or board_x >= GRID_WIDTH:
                        return False
                    if board_y >= GRID_HEIGHT:
                        return False
                    if board_y >= 0 and self.board[board_y][board_x]:
                        return False
        return True
    
    def place_piece(self, piece):
        shape = piece.get_shape()
        for row_idx, row in enumerate(shape):
            for col_idx, cell in enumerate(row):
                if cell:
                    board_x = piece.x + col_idx
                    board_y = piece.y + row_idx
                    
                    if board_y >= 0:
                        self.board[board_y][board_x] = 1
                        self.piece_colors_board[board_y][board_x] = piece.color
    
    def check_lines(self):
        lines_to_clear = []
        for y in range(GRID_HEIGHT):
            if all(self.board[y]):
                lines_to_clear.append(y)
        
        for y in lines_to_clear:
            del self.board[y]
            del self.piece_colors_board[y]
            self.board.insert(0, [0] * GRID_WIDTH)
            self.piece_colors_board.insert(0, [BLACK] * GRID_WIDTH)
        
        cleared = len(lines_to_clear)
        if cleared > 0:
            self.lines_cleared += cleared
            self.score += [100, 300, 500, 800][cleared - 1] * self.level
            self.level = 1 + self.lines_cleared // 10
        
        return cleared
    
    def move_left(self):
        if self.can_place(self.current_piece, self.current_piece.x - 1, self.current_piece.y):
            self.current_piece.x -= 1
    
    def move_right(self):
        if self.can_place(self.current_piece, self.current_piece.x + 1, self.current_piece.y):
            self.current_piece.x += 1
    
    def rotate(self):
        original_rotation = self.current_piece.rotation
        self.current_piece.rotate()
        if not self.can_place(self.current_piece, self.current_piece.x, self.current_piece.y):
            self.current_piece.rotation = original_rotation
    
    def move_down(self):
        if self.can_place(self.current_piece, self.current_piece.x, self.current_piece.y + 1):
            self.current_piece.y += 1
            return True
        else:
            return False
    
    def spawn_new_piece(self):
        self.current_piece = self.next_piece
        self.next_piece = Piece(random.choice(list(PieceType)))
        
        if not self.can_place(self.current_piece, self.current_piece.x, self.current_piece.y):
            self.game_over = True
    
    def update(self, dt):
        if self.game_over:
            return
        
        self.fall_time += dt
        if self.fall_time >= self.fall_speed:
            self.fall_time = 0
            if not self.move_down():
                self.place_piece(self.current_piece)
                self.check_lines()
                self.spawn_new_piece()
    
    def handle_input(self, events):
        for event in events:
            if event.type == pygame.QUIT:
                return "quit"
            if event.type == pygame.KEYDOWN:
                if event.key == pygame.K_LEFT and not self.game_over:
                    self.move_left()
                elif event.key == pygame.K_RIGHT and not self.game_over:
                    self.move_right()
                elif event.key == pygame.K_UP and not self.game_over:
                    self.rotate()
                elif event.key == pygame.K_DOWN and not self.game_over:
                    self.move_down()
                elif event.key == pygame.K_SPACE and not self.game_over:
                    while self.move_down():
                        pass
                elif event.key == pygame.K_r:
                    if self.game_over:
                        return "restart"
                elif event.key == pygame.K_ESCAPE:
                    return "quit"
        return "continue"

class TetrisRenderer:
    def __init__(self, screen):
        self.screen = screen
        self.font = pygame.font.Font(None, 36)
        self.small_font = pygame.font.Font(None, 24)
    
    def draw(self, game):
        self.screen.fill(BLACK)
        
        # Desenhar grade do jogo
        for y in range(GRID_HEIGHT):
            for x in range(GRID_WIDTH):
                rect = pygame.Rect(x * BLOCK_SIZE, y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                pygame.draw.rect(self.screen, GRAY, rect, 1)
                
                if game.board[y][x]:
                    pygame.draw.rect(self.screen, game.piece_colors_board[y][x], rect)
        
        # Desenhar peça atual
        if not game.game_over:
            for block_x, block_y in game.current_piece.get_blocks():
                if block_y >= 0:
                    rect = pygame.Rect(block_x * BLOCK_SIZE, block_y * BLOCK_SIZE, BLOCK_SIZE, BLOCK_SIZE)
                    pygame.draw.rect(self.screen, game.current_piece.color, rect)
                    pygame.draw.rect(self.screen, WHITE, rect, 2)
        
        # Desenhar painél direito
        panel_x = GRID_WIDTH * BLOCK_SIZE + 20
        
        # Próxima peça
        next_text = self.small_font.render("Próxima:", True, WHITE)
        self.screen.blit(next_text, (panel_x, 10))
        
        next_shape = game.next_piece.get_shape()
        for y, row in enumerate(next_shape):
            for x, cell in enumerate(row):
                if cell:
                    rect = pygame.Rect(panel_x + x * BLOCK_SIZE // 2, 50 + y * BLOCK_SIZE // 2, BLOCK_SIZE // 2, BLOCK_SIZE // 2)
                    pygame.draw.rect(self.screen, game.next_piece.color, rect)
                    pygame.draw.rect(self.screen, WHITE, rect, 1)
        
        # Pontuação
        score_text = self.small_font.render(f"Pontos: {game.score}", True, WHITE)
        self.screen.blit(score_text, (panel_x, 150))
        
        # Linhas
        lines_text = self.small_font.render(f"Linhas: {game.lines_cleared}", True, WHITE)
        self.screen.blit(lines_text, (panel_x, 190))
        
        # Nível
        level_text = self.small_font.render(f"Nível: {game.level}", True, WHITE)
        self.screen.blit(level_text, (panel_x, 230))
        
        # Game Over
        if game.game_over:
            game_over_text = self.font.render("FIM DE JOGO!", True, (255, 0, 127))
            restart_text = self.small_font.render("Pressione R para reiniciar", True, YELLOW)
            self.screen.blit(game_over_text, (50, 250))
            self.screen.blit(restart_text, (30, 300))
        
        # Instruções
        instructions = [
            "Setas: Mover",
            "Cima: Rodar",
            "Espaço: Descer",
            "ESC: Sair"
        ]
        for i, instruction in enumerate(instructions):
            text = self.small_font.render(instruction, True, GRAY)
            self.screen.blit(text, (panel_x, 350 + i * 25))
        
        pygame.display.flip()

def main():
    screen = pygame.display.set_mode((SCREEN_WIDTH + 150, SCREEN_HEIGHT))
    pygame.display.set_caption("Tetris")
    clock = pygame.time.Clock()
    
    game = TetrisGame()
    renderer = TetrisRenderer(screen)
    
    running = True
    while running:
        dt = clock.tick(FPS) / 1000.0
        
        events = pygame.event.get()
        action = game.handle_input(events)
        
        if action == "quit":
            running = False
        elif action == "restart":
            game = TetrisGame()
        else:
            game.update(dt)
        
        renderer.draw(game)
    
    pygame.quit()
    sys.exit()

if __name__ == "__main__":
    main()