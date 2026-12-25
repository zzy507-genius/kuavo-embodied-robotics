# Luban 2 - Real Robot Troubleshooting

本文记录鲁班2号 RGB-D 视觉避障系统开发过程中的真实调试问题、定位过程和实验结论。

## 1. RGB-D Camera SDK Environment Issue

**现象：**

运行视觉检测脚本时出现：

`ModuleNotFoundError: No module named 'pyorbbecsdk'`

**原因分析：**

当前 Python 运行环境无法找到 Orbbec SDK Python 模块。不同 Python 环境之间可能存在依赖隔离。

**处理方向：**

- 检查当前 Python 解释器。
- 检查 Orbbec SDK 安装位置。
- 确认运行脚本时使用正确的 Python 环境。
- 避免在未验证依赖的环境中直接运行主程序。

**经验：**

相机 SDK、ROS 环境和 Python 解释器必须保持一致。

## 2. Robot Coordinate Transformation

**现象：**

相机坐标系中的点云无法直接用于机器人前方障碍物判断。

**定位过程：**

- 建立相机到机器人坐标系的旋转矩阵。
- 验证平移向量。
- 使用实际障碍物位置检查转换结果。
- 统一机器人坐标定义：X 前方、Y 左侧、Z 上方。

**经验：**

坐标变换错误会直接导致障碍物位置和方向判断错误。

## 3. IMU Quaternion Convention

**现象：**

不同四元数排列和逆变换方式产生明显不同的姿态误差。

**实验结果：**

| 四元数解释方式 | 中位数误差 |
|---|---:|
| XYZW | 149.814° |
| WXYZ | 0.169° |
| XYZW inverse | 148.629° |
| WXYZ inverse | 5.75° |

**结论：**

本次实验中 WXYZ 解释方式表现最好，应按照实际消息定义统一四元数格式。

## 4. IMU Dynamic Compensation

**现象：**

机器人行走时，机身姿态变化会影响点云的地面估计和障碍物检测。

**实验过程：**

- 读取 ROS IMU 数据。
- 记录机器人运动过程中的姿态变化。
- 对比固定姿态和 IMU 姿态估计。
- 评估地面补偿效果。

**实验结果：**

固定姿态 P95 误差：4.226°。

IMU 姿态 P95 误差：2.312°。

**结论：**

IMU 提供了更好的姿态估计结果，但补偿尚未完成最终控制闭环验收。

## 5. False Obstacle Detection

**现象：**

机器人前方没有实际障碍物时，系统仍可能出现 FRONT_OBSTACLE 或 SIDE_OBSTACLE。

**定位方向：**

- 检查机器人自身结构是否进入检测区域。
- 检查相机坐标变换。
- 检查点云过滤范围。
- 检查地面点和背景点。
- 对比静态与动态检测结果。

**经验：**

不能只根据最近点判断障碍物，需要结合区域、点数和连续帧稳定性。

## 6. Coverage Low During Motion

**现象：**

运行过程中偶尔出现：

`COVERAGE_LOW`

甚至导致倒计时取消：

`COUNTDOWN_CANCEL_COVERAGE_LOW`

**定位过程：**

检查覆盖率计算、远处点云投影和网格占用情况。

曾观察到：

- COVERAGE = 10/10
- COVERAGE = 9/10

说明覆盖率在临界值附近存在波动。

**结论：**

需要进一步分析视野遮挡、深度有效率、点云分布和网格划分，不能简单取消安全检查。

## 7. V11-E Uncertain Classification

**现象：**

出现：

`V11-E: UNCERTAIN`

以及：

`ERROR: nan`

**定位方向：**

- 检查输入数据是否有效。
- 检查姿态误差计算中的零值和无效值。
- 检查不确定状态的处理逻辑。
- 避免将 UNCERTAIN 当作 CLEAR。

**经验：**

安全控制中，数据不确定不能直接解释为没有障碍物。

## 8. Motion Timeout

**现象：**

机器人行走约4秒后自动停止。

**典型日志：**

`STOP REASON: TIME_LIMIT`

`COMMAND DURATION: 4.05`

**定位结果：**

运动时间限制机制正常触发，机器人输出速度归零。

**结论：**

该停止属于时间保护，不应误判为障碍物检测成功。

## 9. Obstacle Stop Validation

**现象：**

机器人在实际行走过程中检测到前方障碍物并停止。

**成功日志示例：**

`STOP REASON: OBSTACLE_STOP`

`GUARD STATUS: FRONT_OBSTACLE`

`ACTUAL SPEED: 0.0`

**实验意义：**

验证了视觉障碍检测与运动控制之间的联动能力。

## 10. Detection Distance Tuning

**现象：**

较大的检测距离可能导致机器人过早停车，较小的检测距离则可能缩短制动余量。

**实验版本：**

- 1.40 m：作为保留的实验版本。
- 1.30 m：作为对比实验版本。
- 1.35 m：曾进行尝试，但受到 COVERAGE_LOW 等问题影响。

**结论：**

最终安全阈值需要结合实际步态、速度、控制延迟和制动距离验证，不能仅根据单次实验确定。

## 11. ROS Odometry Topic Issue

**现象：**

检查 `/odom` 和 `/Odometry` 时，没有收到预期的里程计数据。

**检查结果：**

- `/odom` 存在 `/odom_relay` 发布者，但测试时未收到消息。
- `/Odometry` 当时没有发布者。

**经验：**

ROS Topic 存在不代表数据一定正常发布，需要进一步检查发布节点、消息频率和连接状态。

---

## Engineering Lessons

1. 先验证传感器数据，再验证算法输出。
2. 坐标系和四元数约定必须明确。
3. 静态实验通过不代表动态行走时稳定。
4. 视觉检测必须与运动安全控制分离。
5. 不确定状态必须采取保守处理。
6. 阈值调整必须结合机器人实际步态和制动能力。
7. 每次实机实验都应保存日志和版本信息。

## Future Improvements

- Improve dynamic point cloud compensation.
- Reduce false obstacle detection.
- Improve coverage stability.
- Integrate visual obstacle avoidance with ROS navigation.
- Implement safe stop and resume behavior.
- Explore JEPA-based predictive perception.
