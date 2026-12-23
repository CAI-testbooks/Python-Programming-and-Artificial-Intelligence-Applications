"""DQN 评估（CartPole）。加载 1.DQN训练.py 保存的权重，用贪心策略跑若干回合。"""

import argparse
import os

import gymnasium as gym
import mindspore as ms
import numpy as np
from mindspore import Tensor, nn

BASE_DIR = os.path.dirname(os.path.abspath(__file__))
DEFAULT_CKPT = os.path.join(BASE_DIR, "ckpt", "dqn_policy.ckpt")


class QNet(nn.Cell):
    def __init__(self, obs_dim, act_dim, hidden=128):
        super().__init__()
        self.net = nn.SequentialCell(
            nn.Dense(obs_dim, hidden), nn.ReLU(),
            nn.Dense(hidden, hidden), nn.ReLU(),
            nn.Dense(hidden, act_dim),
        )

    def construct(self, x):
        return self.net(x)


def main():
    parser = argparse.ArgumentParser(description="MindSpore 实现 DQN 评估 CartPole")
    parser.add_argument("--episodes", type=int, default=5, help="评估回合数")
    parser.add_argument("--ckpt_path", type=str, default=DEFAULT_CKPT, help="权重文件路径")
    parser.add_argument("--seed", type=int, default=100, help="随机种子")
    args = parser.parse_args()

    if not os.path.exists(args.ckpt_path):
        raise SystemExit("未找到权重文件：%s\n请先运行 1.DQN训练.py 生成权重。" % args.ckpt_path)

    ms.set_context(mode=ms.PYNATIVE_MODE)
    ms.set_device("CPU")

    env = gym.make("CartPole-v1")
    obs_dim = int(env.observation_space.shape[0])
    act_dim = int(env.action_space.n)

    policy = QNet(obs_dim, act_dim)
    ms.load_param_into_net(policy, ms.load_checkpoint(args.ckpt_path))
    policy.set_train(False)

    rewards = []
    for episode in range(1, args.episodes + 1):
        state, _ = env.reset(seed=args.seed + episode)
        total_reward = 0.0
        done = False
        while not done:
            q = policy(Tensor(state.reshape(1, -1).astype(np.float32)))
            action = int(q.asnumpy().argmax())
            state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated
            total_reward += reward
        rewards.append(total_reward)
        print("评估回合 %d | 得分 %.1f" % (episode, total_reward))

    env.close()
    print("平均得分：%.1f" % (sum(rewards) / len(rewards)))


if __name__ == "__main__":
    main()
