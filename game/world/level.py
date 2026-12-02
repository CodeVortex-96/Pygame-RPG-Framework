
import pygame

from game.settings import TILE_SIZE
from game.world.tile import Tile


# 1 = Parede
# P = Posição inicial do jogador
# 0 = Espaço vazio

LEVEL_MAP = [
    '11111111111111111111111111111111',
    '1P000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '10000000000000000000000000000001',
    '11111111111111111111111111111111',
]


def build_level(layout, obstacle_sprites):
    """
    Interpreta o mapa e instancia os elementos do cenário.

    Retorna:
        tuple: Coordenadas iniciais do jogador.
    """

    player_start_pos = None

    for row_index, row in enumerate(layout):
        for col_index, cell in enumerate(row):

            x = col_index * TILE_SIZE
            y = row_index * TILE_SIZE

            if cell == '1':
                Tile((x, y), [obstacle_sprites])

            elif cell == 'P':
                player_start_pos = (x, y)

    if player_start_pos is None:
        raise ValueError("O mapa não possui uma posição inicial 'P'.")

    return player_start_pos

