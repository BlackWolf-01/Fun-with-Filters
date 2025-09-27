import cv2
import numpy as np
def apply_filter(image, filter_type):
    filter_image = image.copy()
    if filter_type == 'red_tint':
        filter_image[:,:,0] = 1
        filter_image[:,:,1] = 0
    elif filter_type == 'blue_tint':
        filter_image[:,:,1] = 1
        filter_image[:,:,2] = 0    
    elif filter_type == 'green_tint':
        filter_image[:,:,0] = 0
        filter_image[:,:,2] = 0
    elif filter_type == 'increase_red':
        filter_image[:,:,2] = cv2.add(filter_image[:,:,2],50)
    elif filter_type == 'decrease_blue':
        filter_image[:,:,0] = cv2.subtract(filter_image[:,:,0],50)
    return filter_image
image_path = 'dog.6.jpg'
image = cv2.imread(image_path)
if image is None:
    print('Error, image not found')
else:
    filter_type = 'original'
    print('Press the following keys to apply filters')
    print('r - red tint')
    print('b - blue tint')
    print('g - green tint')
    print('i - increase red intensity')
    print('d - decrease blue intensity')
    print('q - quit')
    while True:
        filter_image = apply_filter(image, filter_type)
        cv2.imshow('Filtered Image',filter_image)
        key = cv2.waitKey(0) & 0xFF
        if key == ord('r'):
            filter_type = 'red_tint'
        elif key == ord('b'):
            filter_type = 'blue_tint'
        elif key == ord('g'):
            filter_type = 'green_tint'
        elif key == ord('i'):
            filter_type = 'increase_red'      
        elif key == ord('d'):
            filter_type = 'decrease_blue'
        elif key == ord('q'):
            print('Exitting')
            break
        else:
            print('Invalid Key')
cv2.destroyAllWindows()