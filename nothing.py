import cv2
green_adjust=0
blue_adjust=0
def apply(frame,red_adjust,green_adjust,blue_adjust):
    frame[:, :, 2] = cv2.add(frame[:, :, 2], red_adjust)  
    frame[:, :, 1] = cv2.add(frame[:, :, 1], green_adjust)
    frame[:, :, 0] = cv2.add(frame[:, :, 0], blue_adjust)  
    return frame
print('Press the following keys to apply the filters:')
print('t ---> Increase Red Tint')
print('e ---> Decrease Red Tint')
print('h ---> Increase Green Tint')
print('f ---> Decrease Green Tint')
print('n ---> Increase Blue Tint')
print('v ---> Decrease Blue Tint')
print('o ---> Original (no filter)')
print('q ---> Quit')
cap=cv2.VideoCapture(0)
if not cap.isOpened():
    print('ERROR! Could not find CAMERA...')
    exit()
while True:
    ret,frame = cap.read()
    if not ret:
        print('ERROR! Failed to capture image...')
        break
    filtered_frame = apply(frame.copy(), red_adjust, green_adjust, blue_adjust)
    cv2.imshow('Live Filter - Press q to Quit', filtered_frame)
    key=cv2.waitKey(1)&0xFF
    if key==ord('t'):
        red_adjust+=10
    elif key==ord('e'):
        red_adjust-=10
    elif key==ord('h'):
        green_adjust+=10
    elif key==ord('f'):
        green_adjust-=10
    elif key==ord('n'):
        blue_adjust+=10
    elif key==ord('v'):
        blue_adjust-=10
    elif key==ord('o'):
        red_adjust = green_adjust = blue_adjust = 0
    elif key==ord('q'):
        break

cap.release()
cv2.destroyAllWindows()
