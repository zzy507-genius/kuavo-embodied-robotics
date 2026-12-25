# Robot Vision - Luban 2

鲁班2号人形机器人视觉感知与自主避障系统。

## 1. 项目功能

- Orbbec Gemini 335 RGB-D 深度相机接入
- 深度图处理与三维点云转换
- 基于机器人坐标系的障碍物检测
- 前方与侧方障碍物判断
- 多帧稳定性检测
- IMU 姿态数据融合与地面补偿实验
- ROS 运动控制与视觉安全停车

## 2. 核心技术

- Python
- OpenCV
- NumPy
- Open3D
- ROS1 Noetic
- RGB-D Perception
- Point Cloud Processing
- IMU Sensor Fusion

## 3. 实机验证

保留不同距离阈值下的实机实验版本，记录检测结果、停车表现和系统运行状态。

## 4. 后续开发

- 视觉避障与自主导航融合
- 动态障碍物预测
- JEPA 世界模型接入
- 语义理解与自主抓取
