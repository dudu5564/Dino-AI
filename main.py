import pygame
import sys

from dino import Player, Obstacle, spawn_obstacle
from agent import Agent
from qlearning import QLearning

# Inicialização
pygame.init()

WIDTH = 800
HEIGHT = 400

screen = pygame.display.set_mode((WIDTH, HEIGHT))
pygame.display.set_caption("Dino AI")

clock = pygame.time.Clock()

# Game objects
player = Player(100, 300)
obstacles = []

agent = Agent()
qlearning = QLearning()

spawn_timer = 0

# Loop principal
while True:
    clock.tick(60)

    # Eventos
    for event in pygame.event.get():
        if event.type == pygame.QUIT:
            pygame.quit()
            sys.exit()

    # Spawn de obstáculos
    spawn_timer += 1
    if spawn_timer > 60:
        obstacles.append(spawn_obstacle(WIDTH, 300))
        spawn_timer = 0

    # Estado da IA
    state = agent.get_state(player, obstacles)

    # Escolher ação
    action = qlearning.choose_action(state)

    # Aplicar ação
    agent.apply_action(player, action)

    # Atualizar jogador
    player.update()

    # Atualizar obstáculos
    for obs in obstacles:
        obs.update()

    # Remover obstáculos fora da tela
    obstacles = [obs for obs in obstacles if obs.x > -50]

    # Recompensa
    reward = 1
    done = False

    for obs in obstacles:
        if player.collides(obs):
            reward = -100
            done = True

        elif obs.x < player.x and not obs.passed:
            reward += 10
            obs.passed = True

    next_state = agent.get_state(player, obstacles)

    # Aprendizado
    qlearning.update(state, action, reward, next_state)

    # Reset se morreu
    if done:
        player.reset()
        obstacles.clear()

    # Render
    screen.fill((30, 30, 30))

    player.draw(screen)

    for obs in obstacles:
        obs.draw(screen)

    pygame.display.flip()