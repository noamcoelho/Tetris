# Tetris

Um jogo de Tetris completo feito em Python com Pygame!

## Requisitos

- Python 3.7+
- Pygame

## Instalação

1. Instale os requisitos:
```bash
pip install -r requirements.txt
```

2. Execute o jogo:
```bash
python tetris.py
```

## Controles

- **Setas Esquerda/Direita**: Mover a peça horizontalmente
- **Seta Cima**: Girar a peça
- **Seta Baixo**: Descer a peça lentamente
- **Espaço**: Descer a peça rapidamente até o fundo
- **R**: Reiniciar o jogo (quando game over)
- **ESC**: Sair do jogo

## Regras

- Encaixe as peças do Tetris para formar linhas completas
- Cada linha completa é removida e você ganha pontos
- O jogo acelera conforme você progride de nível
- O jogo termina quando uma peça não pode ser colocada no topo

## Pontuação

- 1 linha: 100 × nível pontos
- 2 linhas: 300 × nível pontos
- 3 linhas: 500 × nível pontos
- 4 linhas: 800 × nível pontos

O nível aumenta a cada 10 linhas completadas, tornando o jogo mais rápido!

## Peças

As 7 peças clássicas do Tetris estão incluídas:
- **I**: Cyan (linha)
- **O**: Amarelo (quadrado)
- **T**: Roxo (T)
- **S**: Verde (S)
- **Z**: Vermelho (Z)
- **J**: Azul (J)
- **L**: Laranja (L)

Divirta-se jogando! 🎮
