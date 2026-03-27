class Agent:
    def __init__(self):
        pass

    # 🔥 DEFINIÇÃO DO ESTADO (ESSENCIAL)
    def get_state(self, player, obstacles):
        closest_dist = float("inf")
        obstacle_height = 0

        for obs in obstacles:
            dist = obs.x - player.x

            if 0 < dist < closest_dist:
                closest_dist = dist
                obstacle_height = obs.height

        # Discretização (transforma contínuo em "faixas")
        distance_bucket = int(closest_dist // 30)

        if obstacle_height > 40:
            height_bucket = 2
        else:
            height_bucket = 1

        # Estado final
        return (distance_bucket, height_bucket, int(not player.on_ground))

    # 🎮 AÇÃO
    def apply_action(self, player, action):
        if action == 0:  # pular
            player.jump()
        elif action == 1:  # não fazer nada
            pass