import numpy as np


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
        # 根据编码后的状态和动作，更新表格
        idx = self.__cal_idx(state_decode)
        self.table[idx, action] += lr * (
            reward + GAMMA * max_q_next - self.table[idx, action])   # 贝尔曼方程
        return self.table[idx, action]

    def get_Q(self, state_decode, action):
        # state_decode 为编码后的状态，action 为动作。返回该状态-动作对的 Q 值
        idx = self.__cal_idx(state_decode)
        return self.table[idx, action]

    def get_best_action(self, state_decode):
        # 返回 state_decode 状态能获得最大 Q 值的动作
        idx = self.__cal_idx(state_decode)
        return np.argmax(self.table[idx])

    def get_max_q(self, state_decode):
        # 返回 state_decode 状态能获得的最大 Q 值
        idx = self.__cal_idx(state_decode)
        return float(np.max(self.table[idx]))


# 补充：演示 Q-table 的建表与更新，便于观察各方法的输入输出
if __name__ == '__main__':
    q = Qtable(action_num=2, state_num=4, s_split_num=6)
    state = np.array([1, 2, 3, 4])          # 4 个离散化后的状态变量
    print("Q 表形状：", q.table.shape)
    print("当前 Q 值：", q.get_Q(state, 0))
    q.update(state, action=0, reward=1, lr=0.5, GAMMA=0.99,
             max_q_next=q.get_max_q(state))
    print("更新后的 Q 值：", q.get_Q(state, 0))
    print("该状态下的最优动作：", q.get_best_action(state))
