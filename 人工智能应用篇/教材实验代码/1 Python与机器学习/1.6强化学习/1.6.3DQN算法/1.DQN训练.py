"""DQN 训练（CartPole）。用 MindSpore 自实现 Q 网络、经验回放与目标网络，不依赖 mindspore_rl。"""

import argparse
import os
import random
from collections import deque

import gymnasium as gym
import mindspore as ms
import numpy as np
from mindspore import Tensor, nn, ops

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


class ReplayBuffer:
    def __init__(self, capacity):
        self.buf = deque(maxlen=capacity)

    def push(self, state, action, reward, next_state, done):
        self.buf.append((state, action, reward, next_state, done))

    def sample(self, batch_size):
        batch = random.sample(self.buf, batch_size)
        state, action, reward, next_state, done = zip(*batch)
        return (np.asarray(state, dtype=np.float32),
                np.asarray(action, dtype=np.int32),
                np.asarray(reward, dtype=np.float32),
                np.asarray(next_state, dtype=np.float32),
                np.asarray(done, dtype=np.float32))

    def __len__(self):
        return len(self.buf)


def sync_target(policy, target):
    for p_t, p in zip(target.trainable_params(), policy.trainable_params()):
        p_t.set_data(p.data)


def main():
    parser = argparse.ArgumentParser(description="MindSpore 实现 DQN 训练 CartPole")
    parser.add_argument("--episode", type=int, default=200, help="训练回合数")
    parser.add_argument("--batch_size", type=int, default=64, help="每批采样数量")
    parser.add_argument("--lr", type=float, default=1e-3, help="学习率")
    parser.add_argument("--gamma", type=float, default=0.99, help="折扣因子")
    parser.add_argument("--buffer_size", type=int, default=50000, help="经验池容量")
    parser.add_argument("--target_update", type=int, default=100, help="目标网络同步间隔（步）")
    parser.add_argument("--train_every", type=int, default=2, help="每隔多少步更新一次网络")
    parser.add_argument("--seed", type=int, default=0, help="随机种子")
    parser.add_argument("--save_path", type=str, default=DEFAULT_CKPT, help="权重保存路径")
    args = parser.parse_args()

    random.seed(args.seed)
    np.random.seed(args.seed)
    ms.set_seed(args.seed)
    ms.set_context(mode=ms.PYNATIVE_MODE)
    ms.set_device("CPU")

    env = gym.make("CartPole-v1")
    obs_dim = int(env.observation_space.shape[0])
    act_dim = int(env.action_space.n)

    policy = QNet(obs_dim, act_dim)
    target = QNet(obs_dim, act_dim)
    sync_target(policy, target)
    target.set_train(False)

    optimizer = nn.Adam(policy.trainable_params(), learning_rate=args.lr)
    onehot = np.eye(act_dim, dtype=np.float32)
    buffer = ReplayBuffer(args.buffer_size)
    gamma = Tensor(args.gamma, ms.float32)

    def forward_fn(states, action_onehot, target_q):
        q = policy(states)
        q_action = (q * action_onehot).sum(axis=1)
        return ((q_action - target_q) ** 2).mean()

    grad_fn = ms.value_and_grad(forward_fn, None, policy.trainable_params())

    def update():
        states, actions, rewards, next_states, dones = buffer.sample(args.batch_size)
        s = Tensor(states)
        s2 = Tensor(next_states)
        r = Tensor(rewards)
        d = Tensor(dones)
        q_next = ops.stop_gradient(target(s2).max(axis=1))
        target_q = r + gamma * (1.0 - d) * q_next
        loss, grads = grad_fn(s, Tensor(onehot[actions]), target_q)
        optimizer(grads)
        return float(loss)

    epsilon = 1.0
    step = 0
    rewards_history = []

    for episode in range(1, args.episode + 1):
        state, _ = env.reset(seed=args.seed + episode)
        total_reward = 0.0
        done = False
        while not done:
            if random.random() < epsilon:
                action = random.randrange(act_dim)
            else:
                q = policy(Tensor(state.reshape(1, -1).astype(np.float32)))
                action = int(q.asnumpy().argmax())

            next_state, reward, terminated, truncated, _ = env.step(action)
            done = terminated or truncated
            buffer.push(state, action, reward, next_state, float(done))
            state = next_state
            total_reward += reward
            step += 1

            if len(buffer) >= args.batch_size and step % args.train_every == 0:
                update()
            if step % args.target_update == 0:
                sync_target(policy, target)

        epsilon = max(0.05, epsilon * 0.99)
        rewards_history.append(total_reward)
        if episode % 10 == 0:
            recent = rewards_history[-10:]
            print("回合 %3d | 本回合得分 %6.1f | 近10回合平均 %6.1f | epsilon %.3f"
                  % (episode, total_reward, sum(recent) / len(recent), epsilon), flush=True)

    env.close()

    os.makedirs(os.path.dirname(args.save_path), exist_ok=True)
    ms.save_checkpoint(policy, args.save_path)
    print("训练完成，权重已保存：", args.save_path)
    print("最后一回合得分：%.1f" % rewards_history[-1])


if __name__ == "__main__":
    main()
