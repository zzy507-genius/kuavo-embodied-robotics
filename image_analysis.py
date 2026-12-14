import cv2
import numpy as np

# 1. 读取图片
image = cv2.imread("test_camera.jpg")

if image is None:
    print("图片读取失败")
    exit()

# 2. 获取图像信息
height, width, channels = image.shape

print("图像宽度:", width)
print("图像高度:", height)
print("图像通道:", channels)
print("数据类型:", image.dtype)

# 3. 分离颜色通道
B, G, R = cv2.split(image)

print("蓝色通道形状:", B.shape)
print("绿色通道形状:", G.shape)
print("红色通道形状:", R.shape)

# 4. 提取中央区域 ROI
roi = image[
    height // 4 : height * 3 // 4,
    width // 4 : width * 3 // 4
]

print("ROI尺寸:", roi.shape)

# 5. 统计ROI区域像素
mean_color = np.mean(roi, axis=(0, 1))

print("ROI平均颜色(BGR):", mean_color)

# 6. 显示结果
cv2.imshow("Original", image)
cv2.imshow("ROI", roi)
cv2.imshow("Blue", B)
cv2.imshow("Green", G)
cv2.imshow("Red", R)

cv2.waitKey(0)
cv2.destroyAllWindows()
