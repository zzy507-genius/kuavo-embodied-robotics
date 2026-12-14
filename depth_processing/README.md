# Depth Processing

## 1. Module Overview

本模块负责基于 Orbbec Gemini 335 深度相机进行原始深度数据采集、数据解析、统计分析与深度图可视化。

该模块是 Kuavo Embodied Robotics 项目中三维视觉感知的基础，为后续障碍物检测、距离估计和自主避障提供数据支持。

## 2. Hardware and Environment

| Item | Configuration |
|---|---|
| Depth Camera | Orbbec Gemini 335 |
| Operating System | Ubuntu 20.04.6 |
| Python | 3.8.10 |
| OpenCV | 4.12.0 |
| NumPy | 1.24.4 |
| Device | /dev/video0 |
| Resolution | 640 × 480 |
| Pixel Format | Z16 |
| Data Type | uint16 |

## 3. Data Acquisition

使用 V4L2 接口采集深度相机数据。

```bash
v4l2-ctl -d /dev/video0 \
--stream-mmap=4 \
--stream-count=30 \
--stream-to=depth.raw
```

采集参数：

- Resolution: 640 × 480
- Frame Count: 30
- Pixel Format: Z16
- Data Type: uint16
- Total Data Size: 18,432,000 bytes

## 4. Data Analysis

使用 NumPy 读取原始深度数据：

```python
import numpy as np

raw = np.fromfile(
    "depth.raw",
    dtype=np.uint16
)

frames = raw.reshape((30, 480, 640))
```

主要处理内容：

- 原始深度数据读取
- 三维矩阵转换
- 无效深度像素过滤
- 有效像素数量统计
- 深度值最小值、最大值和中位数计算
- 中心区域深度统计

### Initial Experimental Results

首次实验中获得的统计结果：

| Metric | Result |
|---|---:|
| Total Pixels per Frame | 307,200 |
| Valid Pixels | 77,408 |
| Invalid Pixels | 229,792 |
| Valid Pixel Ratio | 25.2% |
| Minimum Raw Value | 155 |
| Maximum Raw Value | 25,487 |
| Median Raw Value | 1,540 |
| Center ROI Median | 3,686 |

Note: The depth unit has not yet been calibrated or confirmed. The above values are raw depth measurements.

## 5. Depth Visualization

通过 NumPy 百分位数归一化和 OpenCV 伪彩色映射，将原始深度数据转换为可视化图像。

主要方法：

```python
low = np.percentile(values, 2)
high = np.percentile(values, 98)
```

```python
color = cv2.applyColorMap(
    display,
    cv2.COLORMAP_JET
)
```

此外，通过统计30帧的有效像素数量，选择有效像素最多的一帧作为可视化对象。

输出文件：

```text
depth_best.jpg
```

## 6. Development Progress

- [x] Gemini 335 深度数据采集
- [x] Z16 原始数据读取
- [x] NumPy 深度矩阵解析
- [x] 无效像素过滤
- [x] 深度统计分析
- [x] 多帧有效像素统计
- [x] 最佳帧筛选
- [x] 深度伪彩色可视化
- [ ] 深度单位确认
- [ ] ROI 障碍物分析
- [ ] 障碍物距离估计
- [ ] 连续帧稳定性分析

## 7. Next Steps

1. 分析不同空间区域的有效深度比例。
2. 使用深度中位数估计区域距离。
3. 确认深度值与真实物理距离之间的关系。
4. 实现前方障碍物检测。
5. 为 ROS 自主避障模块提供深度感知数据。

---

**Module Status:** RGB-D Depth Perception - Initial Development

**Project:** Kuavo Embodied Robotics
