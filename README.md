# Kuavo Embodied Robotics

**基于乐聚鲁班2号人形机器人的具身智能自主操作系统**

\<p align="center">   RGB-D Perception · Sensor Fusion · Autonomous Navigation · Embodied AI · Robotic Manipulation \</p>

## 1. 项目简介 | Introduction

本项目基于乐聚鲁班2号（Leju Kuavo）人形机器人，围绕具身智能（Embodied AI）开展视觉感知、多传感器融合、自主导航、自然语言任务理解和机器人操作等方向的学习与研发。

项目的最终目标是构建一个能够理解人类自然语言指令、自主感知环境、规划行动路径、避开障碍物、识别并抓取目标物体，最终完成物品递送任务的人形机器人系统。

**目标任务示例：**

当人类向机器人发出指令：

> 帮我把桌子上的矿泉水拿过来。

机器人能够逐步实现：

1. 理解自然语言指令。
2. 识别并定位目标物体。
3. 感知周围环境及障碍物。
4. 在地图中规划自主导航路径。
5. 避开静态和动态障碍物。
6. 使用机械臂和灵巧手抓取物体。
7. 找到目标人员并完成物品递送。

以上为项目长期研发目标，具体功能将分阶段实现和验证。

## 2. 硬件与开发环境 | Hardware & Environment

| 项目               | 配置                 |
| ---------------- | ------------------ |
| Robot            | Leju Kuavo 2       |
| Operating System | Ubuntu 20.04.6 LTS |
| Python           | 3.8.10             |
| ROS              | ROS1 Noetic        |
| OpenCV           | 4.12.0             |
| NumPy            | 1.24.4             |
| RGB-D Camera     | Orbbec Gemini 335  |
| RGB Interface    | /dev/video6        |
| Depth Interface  | /dev/video0        |
| Depth Format     | Z16                |
| RGB Resolution   | 640×480            |
| Depth Resolution | 640×480            |

## 3. 技术路线 | Technical Roadmap

### Phase 1: RGB Image Processing

- [x] RGB摄像头采集
- [x] 图像读取与保存
- [x] 灰度化处理
- [x] 二值化处理
- [x] Canny边缘检测
- [x] BGR颜色通道分析代码
- [x] ROI区域提取代码

### Phase 2: RGB-D Perception

- [x] Gemini 335深度数据采集
- [x] Z16原始深度数据读取
- [x] NumPy深度矩阵转换
- [x] 无效深度值过滤
- [x] 深度数据统计分析
- [x] 多帧有效像素比例分析
- [x] 最佳帧筛选
- [x] 深度图伪彩色可视化
- [ ] 深度数据单位确认
- [ ] 深度ROI分析与距离估计

### Phase 3: Object Detection & 3D Localization

- [ ] YOLO目标检测
- [ ] RGB与Depth数据关联
- [ ] 目标深度估计
- [ ] 相机坐标系三维定位
- [ ] 相机内外参标定

### Phase 4: Multi-Sensor Fusion & Navigation

- [ ] 激光雷达数据接入
- [ ] RGB-D与激光雷达融合
- [ ] 障碍物检测
- [ ] ROS视觉感知节点
- [ ] 动态障碍物处理
- [ ] 自主导航与避障

### Phase 5: Language-Guided Task Planning

- [ ] 自然语言指令理解
- [ ] 语音识别与交互
- [ ] 视觉语言模型（VLM）研究
- [ ] 大语言模型（LLM）任务规划
- [ ] 任务状态机与行为树
- [ ] 语义地图与目标搜索

### Phase 6: Robotic Manipulation

- [ ] 机械臂运动学
- [ ] 目标物体三维定位
- [ ] 视觉引导抓取
- [ ] 灵巧手控制
- [ ] 双臂协作
- [ ] 人机交互与物品递送

## 4. Repository Structure

```text
Kuavo-embodied-robotics/
│
├── camera/
│   └── camera_test.py
│
├── image_processing/
│   └── image_analysis.py
│
├── depth_processing/
│   ├── depth_analysis.py
│   ├── depth_visualization.py
│   └── depth_roi_analysis.py
│
├── perception/
│
├── sensor_fusion/
│
├── navigation/
│
├── language_understanding/
│
├── task_planning/
│
├── manipulation/
│
├── experiments/
│
├── docs/
│
├── .gitignore
└── README.md
```

## 5. Current Progress

当前处于RGB-D视觉感知基础阶段。

已经完成Orbbec Gemini 335彩色图像和Z16深度数据的采集与初步处理，能够使用Python、OpenCV和NumPy进行图像处理、深度矩阵解析、多帧数据统计及深度图可视化。

正在推进深度ROI分析、距离估计和障碍物感知，为后续自主避障和视觉融合导航建立基础。

## 6. Core Technologies

- Python / C++
- NumPy / OpenCV
- PyTorch / YOLO
- RGB-D Perception
- Point Cloud Processing
- SLAM
- ROS
- Sensor Fusion
- Robot Kinematics
- Motion Planning
- LLM / VLM
- Embodied AI

## 7. Project Goal

最终实现一个具备自然语言任务理解、环境视觉感知、自主导航、动态避障、目标物体识别、机械臂抓取和人机交互递送能力的具身智能人形机器人系统。

**From Perception to Action. From Language to Real-world Tasks.**

---

*This project is under continuous development. All completed modules will be documented with source code, experiments, and reproducible results.*
# Kuavo Embodied Robotics - Luban 2

**基于 RGB-D 视觉感知与 ROS 的人形机器人自主避障项目**

## 1. Project Overview

本项目基于 Leju Kuavo Luban 2 人形机器人，研究机器人视觉感知、三维环境理解、障碍物检测与自主运动控制。

项目以 Orbbec Gemini 335 RGB-D 相机为主要视觉传感器，结合 IMU 和 ROS1 Noetic，逐步构建机器人视觉避障系统。

## 2. Hardware & Software

| Category | Configuration |
|---|---|
| Robot | Leju Kuavo Luban 2 |
| RGB-D Camera | Orbbec Gemini 335 |
| Operating System | Ubuntu 20.04 |
| ROS | ROS1 Noetic |
| Programming | Python, C++ |
| Vision | OpenCV, NumPy |
| Point Cloud | Open3D |
| Sensor Fusion | RGB-D + IMU |

## 3. Main Modules

### Camera and Image Processing
- RGB and depth stream acquisition
- Image preprocessing
- Depth image analysis

### 3D Perception
- Depth-to-point-cloud conversion
- Camera-to-robot coordinate transformation
- Obstacle distance estimation
- Front and side obstacle detection
- Multi-frame obstacle stability analysis

### Sensor Fusion
- ROS IMU data acquisition
- Quaternion convention verification
- Dynamic attitude estimation experiments
- Ground compensation experiments

### Robot Motion Control
- ROS motion control integration
- Time-limited walking
- Vision-triggered emergency stopping
- Motion safety guard

## 4. Real Robot Experiments

Two obstacle detection distance configurations are retained for comparison:

- 1.40 m: retained real-robot experiment baseline.
- 1.30 m: comparative experiment configuration.

The system has demonstrated obstacle-triggered stopping and time-limit stopping on the real robot.

The complete navigation stop-and-resume loop is still under development.

## 5. Repository Structure

```text
.
├── camera/
├── image_processing/
├── depth_processing/
├── robot_vision/
├── demos/
│   ├── 1.40m/
│   └── 1.30m/
├── docs/
│   ├── 实机实验与故障复盘.docx
│   ├── EXPERIMENTS.md
│   └── TROUBLESHOOTING.md
└── README.md
```

## 6. Engineering Challenges

The project includes practical debugging and experiments involving:

- RGB-D sensor integration
- 3D coordinate transformation
- Point cloud false-positive filtering
- IMU quaternion conventions
- Dynamic robot attitude compensation
- ROS motion control integration
- Coverage instability
- Obstacle detection threshold tuning

## 7. Future Development

1. Integrate visual obstacle avoidance with ROS navigation.
2. Implement obstacle-triggered navigation stop and resume.
3. Develop dynamic obstacle perception and prediction.
4. Explore JEPA-based world models.
5. Extend the system toward semantic understanding and object grasping.

## 8. Project Status

This is an ongoing real-robot engineering and research project.

Experimental results are documented separately. Configurations and demonstrations should be considered experimental until their corresponding validation is complete.
