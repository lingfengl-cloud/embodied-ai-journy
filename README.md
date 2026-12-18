# Embodied AI Journey

## Day 1: CartPole 仿真闭环与控制对比

| 策略 | 坚持步数 | 核心逻辑 |
| :--- | :--- | :--- |
| 随机动作 (`random_test.py`) | XX 步 | 盲目左右推，杆子迅速倾倒 |
| 反馈控制 (`rule_control.py`) | 300 步 | 结合杆子角度与角速度，向倾倒方向接住 |

### 效果对比
**随机策略：**
![Random](01-cartpole/random.gif)

**反馈控制：**
![Rule Control](01-cartpole/rule.gif)