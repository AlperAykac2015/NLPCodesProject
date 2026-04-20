import numpy as np
import gymnasium as gym
from gymnasium import Env
from gymnasium.spaces import Discrete

env = gym.make('MountainCar-v0')


from stable_baselines3.ppo import PPO


model = PPO('MlpPolicy', env, learning_rate=0.01, n_epochs=50)
model.learn(50000, progress_bar=True)


env.close()


env = gym.make('MountainCar-v0', render_mode='human')


obs, _ = env.reset()
count = 0
while True:
    action, _ = model.predict(obs)
    obs, reward, done, truncated, _ = env.step(action)
    env.render()
    count += 1
    if done or truncated:
        break
env.close()


print(f'Total count: {count}')
