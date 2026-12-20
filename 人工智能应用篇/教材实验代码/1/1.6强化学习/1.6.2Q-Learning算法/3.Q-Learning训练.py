import random
import time

import numpy as np

try:
    import gymnasium as gym          # 推荐：pip install gymnasium
except ImportError:                  # 兼容旧版 gym
    import gym

EPISODE = 200            # 教材为 100000，此处为课堂演示取值
RENDER = False           # 是否打开可视化窗口（需要 pygame）


class Qtable:
    def __init__(self, action_num=2, state_num=4, s_split_num=6):
        self.action_num = action_num
        self.s_split_num = s_split_num
        self.table = np.random.uniform(
            low=0, high=1, size=(s_split_num ** state_num, action_num))

    def __cal_idx(self, state_decode):
        idx = 0
        length = len(list(state_decode))
        for i in range(length):
            idx += state_decode[length - i - 1] * (self.s_split_num ** i)
        return idx

    def update(self, state_decode, action, reward, lr, GAMMA, max_q_next):
        idx = self.__cal_idx(state_decode)
        self.table[idx, action] += lr * (
            reward + GAMMA * max_q_next - self.table[idx, action])
        return self.table[idx, action]

    def get_Q(self, state_decode, action):
        idx = self.__cal_idx(state_decode)
        return self.table[idx, action]

    def get_best_action(self, state_decode):
        idx = self.__cal_idx(state_decode)
        return np.argmax(self.table[idx])

    def get_max_q(self, state_decode):
        idx = self.__cal_idx(state_decode)
        return float(np.max(self.table[idx]))


class environment:
    def __init__(self, env, low, high, s_split_num):
        self.env = env
        self.low = low
        self.high = high
        self.s_split_num = s_split_num

    def __decode(self, state):
        st_decode = []
        for i in range(len(state)):
            a = np.linspace(self.low[i], self.high[i], self.s_split_num - 1)
            idx = np.digitize(state[i], a)
            st_decode.append(idx)
        return np.array(st_decode)

    def reset(self):
        out = self.env.reset()
        state = out[0] if isinstance(out, tuple) else out
        return self.__decode(state)

    def step(self, action):
        result = self.env.step(int(action))
        if len(result) == 5:
            s_t, reward, terminated, truncated, info = result
            done = terminated or truncated
        else:
            s_t, reward, done, info = result
        s_t = self.__decode(s_t)
        return s_t, reward, done, info


def train(episode, env):
    s_split_num = 6
    Q_table = Qtable(action_num=2, state_num=4, s_split_num=s_split_num)
    low = [-2.4, -3.0, -0.5, -2.0]
    high = [2.4, 3.0, 0.5, 2.0]
    envir = environment(env=env, low=low, high=high, s_split_num=s_split_num)
    step_num_list = [200]
    for e in range(episode):
        start = time.time()
        epsilon = 10 / (e + 1)
        s_t = envir.reset()
        action = env.action_space.sample()          # 随机从动作空间中选取动作
        s_t, reward, done, info = envir.step(action)  # 根据动作获取下一步的信息
        step_num = 1
        while not done:
            if RENDER:
                env.render()                        # 环境展示
            if random.random() <= epsilon:
                # 探索，随机选择一个动作
                action = env.action_space.sample()
            else:
                # 利用，根据表中数据选择能获得最大 Q 值的动作
                action = Q_table.get_best_action(s_t)

            s_t1, reward, done, info = envir.step(action)
            if done:
                reward = 1 if step_num > np.max(step_num_list) else -1
            else:
                reward = 0
            step_num += 1
            max_q_next = Q_table.get_max_q(s_t1)
            Q_table.update(state_decode=s_t, action=action, reward=reward,
                           lr=0.5, GAMMA=0.99, max_q_next=max_q_next)

            s_t = s_t1
        end = time.time()
        print('Episode:{0:d}'.format(e),
              ' time:{0:.4f}'.format(end - start),
              ' step_num:{0:d}'.format(step_num),
              ' reward:{0:d}'.format(reward)
              )

        step_num_list.append(step_num)
        if e % 1000 == 0:
            np.save('step_num_' + str(e) + '.npy', np.array(step_num_list))

    return step_num_list


if __name__ == '__main__':
    env = gym.make('CartPole-v1').unwrapped
    step_nums = train(episode=EPISODE, env=env)
    env.close()
    print("最后 10 轮的坚持步数：", step_nums[-10:])
