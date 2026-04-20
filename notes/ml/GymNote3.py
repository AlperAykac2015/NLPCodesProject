import numpy as np
import gymnasium as gym
from gymnasium import Env
from gymnasium.spaces import Discrete

"""
Actions:


LEFT = 0
UP = 1
RIGHT = 2
DOWN = 3


"""

GOAL_POS = 2


class MyEnv(Env):
    def __init__(self, render_mode=None):
        super().__init__()
        self.observation_space = Discrete(9)
        self.action_space = Discrete(4)
        self._holes = [0, 1, 8]
        self._pos_dict = {3: (5, 0, 4, 6), 4: (3, 1, 5, 7), 5: (4, 2, 3, 8), 6: (8, 3, 7, 0), 7: (6, 4, 8, 1)}
        self.render_mode = render_mode

    def reset(self, seed=None, options=None):
        super().reset(seed=seed, options=options)
        none_holes = list(set(range(self.observation_space.n)).difference(self._holes + [GOAL_POS]))
        self._agent_pos = np.random.choice(none_holes)
        return self._agent_pos, {}

    def step(self, action):
        if self._agent_pos == GOAL_POS:
            raise GoalPositionError()

        if self._agent_pos in self._holes:
            raise HolePositionError()

        newpos = self._pos_dict.get(self._agent_pos)[action]
        self._agent_pos = newpos

        if newpos in self._holes:
            reward = -10
            terminated = True
        elif newpos == GOAL_POS:
            reward = 10
            terminated = True
        else:
            reward = -1
            terminated = False

        return newpos, reward, terminated, False, {}

    def render(self):
        s = ''
        for row in range(3):
            for col in range(3):
                pos = row * 3 + col
                if pos in self._holes:
                    if self._agent_pos == pos:
                        s += 'Q '
                    else:
                        s += 'X '
                elif pos == GOAL_POS:
                    if self._agent_pos == pos:
                        s += 'Q '
                    else:
                        s += 'G '
                elif pos == self._agent_pos:
                    s += 'A '
                else:
                    s += '. '
            s += '\n'
        if self.render_mode == 'human':
            print(s)
        elif self.render_mode == 'ansi':
            return s


class GoalPositionError(Exception):
    def __str__(self):
        return 'Agent already at goal position'


class HolePositionError(Exception):
    def __str__(self):
        return 'Agent already at hole position'


from stable_baselines3.dqn import DQN

env = MyEnv(render_mode='ansi')
model = DQN(policy="MlpPolicy", env=env, verbose=1)
model.learn(10000)
env.close()

import time

obs, _ = env.reset()
print('\x1b[1J' + env.render(), end='')
time.sleep(2)
while True:
    action, _ = model.predict(obs)
    obs, reward, terminated, truncated, _ = env.step(int(action))
    print('\x1b[1J' + env.render(), end='')
    if terminated or truncated:
        break
    time.sleep(2)

env.close()
