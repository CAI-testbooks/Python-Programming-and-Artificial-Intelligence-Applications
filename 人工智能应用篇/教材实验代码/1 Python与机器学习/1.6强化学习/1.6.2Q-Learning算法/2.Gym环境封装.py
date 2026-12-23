import numpy as np

try:
    import gymnasium as gym          # 推荐：pip install gymnasium
    GYM_API = "gymnasium"
except ImportError:                  # 兼容旧版 gym
    try:
        import gym
        GYM_API = "gym"
    except ImportError:
        raise SystemExit("未安装强化学习环境，请先执行：python -m pip install gymnasium")


class environment:
    def __init__(self, env, low, high, s_split_num):
        # low 和 high 分别是各个状态取值的最低值和最高值
        # s_split_num 是一个整数，表示将一个连续状态转换为 s_split_num 个离散状态
        self.env = env
        self.low = low
        self.high = high
        self.s_split_num = s_split_num

    def __decode(self, state):
        # 将连续状态离散化编码，返回一个一维数组
        st_decode = []
        for i in range(len(state)):
            a = np.linspace(self.low[i], self.high[i], self.s_split_num - 1)
            idx = np.digitize(state[i], a)
            st_decode.append(idx)
        return np.array(st_decode)

    def reset(self):
        # 补充：复位环境并返回离散化后的初始状态
        out = self.env.reset()
        state = out[0] if isinstance(out, tuple) else out
        return self.__decode(state)

    def step(self, action):
        # 游戏运行一步，返回当前状态、奖励、是否结束、调试信息
        result = self.env.step(int(action))
        if len(result) == 5:                     # Gymnasium / Gym ≥ 0.26
            s_t, reward, terminated, truncated, info = result
            done = terminated or truncated
        else:                                    # 教材使用的旧版 Gym
            s_t, reward, done, info = result
        s_t = self.__decode(s_t)
        return s_t, reward, done, info


# 补充：演示环境封装后的输出
if __name__ == '__main__':
    env = gym.make('CartPole-v1').unwrapped
    envir = environment(env=env, low=[-2.4, -3.0, -0.5, -2.0],
                        high=[2.4, 3.0, 0.5, 2.0], s_split_num=6)
    s_t = envir.reset()
    print("Gym 接口：", GYM_API)
    print("离散化后的初始状态：", s_t)
    s_t1, reward, done, info = envir.step(env.action_space.sample())
    print("执行一步后：", s_t1, "奖励：", reward, "结束：", done)
    env.close()
