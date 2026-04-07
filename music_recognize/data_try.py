import pinocchio as pin
import numpy as np
import csv
import meshcat.geometry as g
import meshcat.transformations as tf
from meshcat.servers.zmqserver import start_zmq_server_as_subprocess


# 加载Franka机械臂的URDF模型
urdf_path = "/mnt/franka.urdf"  # 请将此路径替换为你实际的Franka机械臂URDF文件路径
model = pin.buildModelFromUrdf(urdf_path)
data = model.createData()

# 从CSV文件中读取关节角度数据
joint_angles = []
with open('"D:\graduate_design//trajectory_planning//test.csv"', 'r', newline='') as csvfile:
    reader = csv.reader(csvfile)
    for row in reader:
        joint_angles.append([float(x) for x in row])
joint_angles = np.array(joint_angles)

# 启动Meshcat服务器
proc, vis = start_zmq_server_as_subprocess()

# 加载机械臂到Meshcat可视化环境
vis["robot"].set_object(g.URDFModelGeometry(urdf_path))

# 进行运动学正解计算、打印末端位姿并更新可视化
for q in joint_angles:
    pin.forwardKinematics(model, data, q)
    pin.updateFramePlacements(model, data)

    # 打印末端位姿
    end_effector_id = model.getFrameId('panda_link8')  # 'panda_link8'是Franka机械臂末端执行器的帧ID，根据实际情况调整
    end_effector_pose = data.oMf[end_effector_id]
    print("末端位姿：")
    print(end_effector_pose)

    # 更新可视化
    for i, frame in enumerate(model.frames):
        if frame.type == pin.FrameType.BODY:
            M = data.oMf[frame.id]
            X = np.array(M.homogeneous)
            vis["robot"]["links"][frame.name].set_transform(X)
