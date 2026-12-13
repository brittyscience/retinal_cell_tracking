
# prepare and modify the image data
#How do I prepare data for analysis? 

#grayscale conversion, contrast enchancement, noise reduction, 
# compare propertiies before and post preprocessing 
from config import DATA_DIR

import cv2
from config import PROJECT_DIR

video_path = PROJECT_DIR / "data" / "all_1-6_20231017_frame_ref6967_001_1p4gausblur_25frameave_cropped.avi"

video = cv2.VideoCapture(str(video_path))

print(video.isOpened())

#Check to see if my computer inspects 