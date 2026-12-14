import numpy as np

# 1. 读取原始深度数据
depth_raw = np.fromfile("depth.raw", dtype=np.uint16)

# 2. 检查数据数量
print("数据总量:", depth_raw.size)

# 3. 转换成三维数组（30帧）
depth_frames = depth_raw.reshape((30, 480, 640))

print("数据形状:", depth_frames.shape)
print("数据类型:", depth_frames.dtype)

# 4. 取第一帧
depth = depth_frames[0]

# 5. 统计有效深度值
valid_depth = depth[depth > 0]

print("有效像素数量:", valid_depth.size)
print("无效像素数量:", depth.size - valid_depth.size)

if valid_depth.size > 0:
    print("最小原始值:", np.min(valid_depth))
    print("最大原始值:", np.max(valid_depth))
    print("中位数:", np.median(valid_depth))

# 6. 获取中心区域
center_region = depth[220:260, 300:340]
center_valid = center_region[center_region > 0]

if center_valid.size > 0:
    print("中心区域深度中位数:", np.median(center_valid))
else:
    print("中心区域没有有效深度")
