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
    pole_angle = obs[2]
    pole_velocity = obs[3]
    # 杆子往哪边倒，小车就往哪边推去接住它
    action = 1 if (pole_angle + 0.1 * pole_velocity) > 0 else 0
    obs, reward, terminated, truncated, info = env.step(action)
    total_reward += reward
    if terminated or truncated:
        break

env.close()
imageio.mimsave("rule.gif", frames, fps=30)
print(f"反馈控制坚持了 {int(total_reward)} 步，已保存为 rule.gif")