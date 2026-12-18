import os
os.environ["SDL_VIDEODRIVER"] = "dummy"

import gymnasium as gym
import imageio

env = gym.make("CartPole-v1", render_mode="rgb_array")
obs, info = env.reset(seed=42)

frames = []
total_reward = 0

for step in range(300):
    frames.append(env.render())
    action = env.action_space.sample()  # 完全随机左右推
    obs, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    if terminated or truncated:
        break

env.close()
imageio.mimsave("random.gif", frames, fps=30)
print(f"随机策略坚持了 {int(total_reward)} 步，已保存为 random.gif")