import cv2
import numpy as np

cap = cv2.VideoCapture(0)
cap.set(cv2.CAP_PROP_FRAME_WIDTH, 1280)
cap.set(cv2.CAP_PROP_FRAME_HEIGHT, 720)
detector = cv2.QRCodeDetector()

while cap.isOpened():
        ret, frame = cap.read()
        
        if not ret:
            print("Failed to grab frame.")
            break
        
        key = cv2.waitKey(1) & 0xFF
        if key == ord('s'):
            cv2.imwrite("captured_image.jpg", frame)
            print("Image saved!")
        elif key == ord('q'):
            break

def readQRCode(pos): 
    if ret != False:
        cv2.imwrite("captured_image.jpg", frame)
        print("Image saved!")
        img = "captured_image.jpg"
    else:
        return None

    if (pos == 'lm'):
        cropped_img = img[0:719, 0,319]
        print(pos)
    elif (pos == 'cl'):
        cropped_img = img[0:719, 320,639]
        print(pos)
    elif (pos == 'cr'):
        cropped_img = img[0:719, 640,959]
        print(pos)
    elif (pos == 'rm'):
        cropped_img = img[0:719, 960,1279]
        print(pos)
    
    data, bbox, _ = detector.detectAndDecode(cropped_img)

    if data:
        return data
    return None
    

cap.release()
cv2.destroyAllWindows()