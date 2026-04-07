import pandas as pd
import numpy as np
import matplotlib.pyplot as plt
from mpl_toolkits.mplot3d import Axes3D
from scipy.signal import savgol_filter

# 加载数据
df = pd.read_csv('D:\graduate_design//trajectory_planning//test.csv', header=None)

# Franka Research 3 机械臂的 DH 参数
dh_params = np.array([
    [0, 0, 0.333, 0],
    [-np.pi / 2, 0, 0, 0],
    [np.pi / 2, 0, 0.316, 0],
    [np.pi / 2, 0.0825, 0, 0],
    [-np.pi / 2, -0.0825, 0.384, 0],
    [np.pi / 2, 0, 0, 0],
    [np.pi / 2, 0.088, 0.107, 0]
])


# 定义函数来计算齐次变换矩阵
def homogenous_transform(alpha, a, d, theta):
    return np.array([
        [np.cos(theta), -np.sin(theta) * np.cos(alpha), np.sin(theta) * np.sin(alpha), a * np.cos(theta)],
        [np.sin(theta), np.cos(theta) * np.cos(alpha), -np.cos(theta) * np.sin(alpha), a * np.sin(theta)],
        [0, np.sin(alpha), np.cos(alpha), d],
        [0, 0, 0, 1]
    ])


# 初始化存储末端位置的列表
end_effector_positions = []

# 遍历每一行数据（每个时间点）
for index in range(df.shape[0]):
    # 获取当前时间点的关节角度
    joint_angles = df.iloc[index, 1:].values

    # 初始化齐次变换矩阵为单位矩阵
    T = np.eye(4)

    # 计算正向运动学
    for i in range(len(joint_angles)):
        alpha, a, d, _ = dh_params[i]
        theta = joint_angles[i]
        T_i = homogenous_transform(alpha, a, d, theta)
        T = np.dot(T, T_i)

    # 获取末端位置
    end_effector_position = T[:3, 3]
    end_effector_positions.append(end_effector_position)

# 将末端位置列表转换为 numpy 数组
end_effector_positions = np.array(end_effector_positions)

# 对末端位置数据进行平滑处理
window_length = 11  # 窗口长度，必须是奇数
polyorder = 2  # 多项式阶数
smoothed_positions = np.zeros_like(end_effector_positions)
for i in range(3):
    smoothed_positions[:, i] = savgol_filter(end_effector_positions[:, i], window_length, polyorder)

# 设置图片清晰度
plt.rcParams['figure.dpi'] = 300

# 设置 matplotlib 支持中文
plt.rcParams['font.sans-serif'] = ['WenQuanYi Zen Hei']
plt.rcParams['axes.unicode_minus'] = False

# 绘制平滑后的机械臂末端轨迹
fig = plt.figure()
ax = fig.add_subplot(111, projection='3d')
ax.plot(smoothed_positions[:, 0], smoothed_positions[:, 1], smoothed_positions[:, 2])
ax.set_xlabel('X')
ax.set_ylabel('Y')
ax.set_zlabel('Z')
ax.set_title('Franka Research 3')

plt.show()