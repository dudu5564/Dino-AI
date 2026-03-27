import random

class QLearning:
    def __init__(self):
        self.q_table = {}

        # 🔧 Hiperparâmetros
        self.alpha = 0.1        # taxa de aprendizado
        self.gamma = 0.95       # fator de desconto
        self.epsilon = 1.0      # exploração inicial
        self.epsilon_min = 0.01
        self.epsilon_decay = 0.0005

        self.actions = [0, 1]  # 0 = pular, 1 = nada

    def get_q(self, state, action):
        return self.q_table.get((state, action), 0.0)

    def choose_action(self, state):
        # Exploração vs exploração
        if random.random() < self.epsilon:
            return random.choice(self.actions)
        else:
            return self.best_action(state)

    def best_action(self, state):
        q_values = [self.get_q(state, a) for a in self.actions]
        max_q = max(q_values)

        # Se tiver empate, escolhe aleatório entre os melhores
        best_actions = [a for a, q in zip(self.actions, q_values) if q == max_q]
        return random.choice(best_actions)

    def update(self, state, action, reward, next_state):
        current_q = self.get_q(state, action)

        # Melhor valor futuro
        next_q = max([self.get_q(next_state, a) for a in self.actions])

        # Equação de Bellman
        new_q = current_q + self.alpha * (reward + self.gamma * next_q - current_q)

        self.q_table[(state, action)] = new_q

        # 🔥 Decaimento do epsilon (menos aleatório com o tempo)
        if self.epsilon > self.epsilon_min:
            self.epsilon -= self.epsilon_decay