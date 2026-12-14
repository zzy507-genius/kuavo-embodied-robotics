import cv2
import numpy as np

# 1. 读取30帧深度数据
raw = np.fromfile("depth.raw", dtype=np.uint16)
frames = raw.reshape((30, 480, 640))

# 2. 统计每一帧的有效像素比例
valid_counts = np.count_nonzero(frames, axis=(1, 2))
valid_ratios = valid_counts / (480 * 640) * 100

print("========== 30帧深度质量分析 ==========")

for i in range(30):
    print(f"第{i+1}帧：有效像素比例 {valid_ratios[i]:.2f}%")

# 3. 找到有效像素最多的一帧
best_index = np.argmax(valid_counts)
depth = frames[best_index]

print("\n最佳帧编号:", best_index + 1)
print("最佳帧有效比例:", valid_ratios[best_index], "%")

# 4. 提取有效深度值
mask = depth > 0
values = depth[mask]

# 5. 创建深度可视化图
display = np.zeros((480, 640), dtype=np.uint8)

if values.size > 0:
    low = np.percentile(values, 2)
    high = np.percentile(values, 98)

    if high > low:
        normalized = np.clip(
            (depth.astype(np.float32) - low)
            / (high - low) * 255,
            0, 255
        )

        display[mask] = normalized[mask].astype(np.uint8)

# 6. 转换为伪彩色
color = cv2.applyColorMap(display, cv2.COLORMAP_JET)

# 7. 保存最佳帧
cv2.imwrite("depth_best.jpg", color)

print("最佳深度图已保存：depth_best.jpg")

# 8. 显示
cv2.imshow("Best Depth Frame", color)
cv2.waitKey(0)
cv2.destroyAllWindows()
