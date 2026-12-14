
import cv2

# 打开彩色摄像头
cap = cv2.VideoCapture("/dev/video6", cv2.CAP_V4L2)

if not cap.isOpened():
    print("摄像头打开失败！")
    exit()

print("摄像头启动成功！")

while True:
    ret, frame = cap.read()

    if not ret:
        print("图像读取失败！")
        break

    height, width, channels = frame.shape

    cv2.imshow("Gemini 335 Camera", frame)

    key = cv2.waitKey(1) & 0xFF

    if key == ord('s'):
        cv2.imwrite("test_scene.jpg", frame)
        print("图片保存成功！")

    elif key == ord('q'):
        break

cap.release()
cv2.destroyAllWindows()

print("程序结束")

