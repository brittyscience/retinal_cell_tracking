
# Modular script

# The goal of this script is to load video and understand the original data

# As always import path from config.py

# Third-party libraries for needed packages 
import cv2
import matplotlib.pyplot as plt
import numpy as np

# Local project imports
from config import DATA_DIR, PROJECT_DIR

video_path = PROJECT_DIR / "data" / "all_1-6_20231017_frame_ref6967_001_1p4gausblur_25frameave_cropped.avi"

video = cv2.VideoCapture(str(video_path))

print(video.isOpened())

# if the output is true above, then we know the file is successfully opened
# by openCV. Next step to see if the frame can be read

ret, frame = video.read()

print("Frame successfully read:", ret)

# if output reads true, next step is to find out what data is contained in OpenCV file

print("Shape:", frame.shape)
print("Data type:", frame.dtype)
print("Minimum intensity:", frame.min())
print("Maximum intensity:", frame.max())



plt.imshow(frame)
plt.show()
#make sure total frame is an integer for the loop below 
# to work properly 
total_frames = int(video.get(cv2.CAP_PROP_FRAME_COUNT))

print("Total frames:", total_frames)

# Use the total number of frames and FPS to calculate
# the duration of the video in seconds.

fps = video.get(cv2.CAP_PROP_FPS)


print("Frames per second:", fps)
print("Total frames:", total_frames)

#where math happens
if fps > 0:
    duration = total_frames / fps
    print("Video duration (seconds):", duration)
else:
    print("Frame rate unavailable")


# playing with data a bit to understand it 

#find specific frame code block to try 

frame_number = 100

video.set(cv2.CAP_PROP_POS_FRAMES, frame_number)
ret, frame = video.read()

if ret:
    plt.imshow(cv2.cvtColor(frame, cv2.COLOR_BGR2RGB))
    plt.title(f"Frame {frame_number}")
    plt.show()
else:
    print("Could not read frame.")

#lets see what one pixel shows in intensity?

print(frame[100, 300])

#lets use numpy to save time to compare.

# numpy array synatax structure is designed to compares two arrays np.array_equal(array1, array2)
#if true, it means equal 


blue = frame[:, :, 0]
green = frame[:, :, 1]
red = frame[:, :, 2]

print(np.array_equal(blue, green))
print(np.array_equal(green, red))

#Below is to check whether intensity is equal for all channels across
# 706 frames First this is a test run.

#write a loop... we have 706 frames, range() starts at 0 by default, 
#if its index i use 705, but range, 706 and this loop use range. number 3
# is a quick test run

video.set(cv2.CAP_PROP_POS_FRAMES, 0)
# this is important to make sure OpenCV starts from frame 0 is the starting point for the loop below.

for i in range(3):
    ret, frame = video.read()

    blue = frame[:, :, 0]
    green = frame[:, :, 1]
    red = frame[:, :, 2]

    print(np.array_equal(blue, green))
    print(np.array_equal(green, red))

    #should see 6 true since there are two comparision for each channels. Lets scale up!

    #scaling up 

video.set(cv2.CAP_PROP_POS_FRAMES, 0)
# this is important to make sure OpenCV starts from frame 0 is the starting point for the loop below.


#lets hope all is true

all_channels_equal = True
frames_checked = 0 

# the loop has been tested with 706, now instead of hard coding,
# use total_frame variable instead to make it more dynamic.
for i in range(total_frames):
    ret, frame = video.read()

    if not ret:
        print(f"Could not read frame {i}.")
        break

    blue = frame[:, :, 0]
    green = frame[:, :, 1]
    red = frame[:, :, 2]
    frames_checked += 1 # making sure all frames are counted successfully

    if not (np.array_equal(blue, green) and 
            np.array_equal(green, red)):
        all_channels_equal = False
        print("channel frames is not the same at frame:", i)

   

print("Frames checked:", frames_checked)
print("All channels identical:", all_channels_equal)

#since the return above shows 3 channels intensities being the same in RGB. lets see how it looks like in grayscale? 

# Return to the first frame
video.set(cv2.CAP_PROP_POS_FRAMES, 0)
ret, frame = video.read()

gray = frame[:, :, 0]

# Display the original and contrast-adjusted images
fig, axes = plt.subplots(1, 2, figsize=(12, 5))

axes[0].imshow(gray, cmap="gray", vmin=0, vmax=255)
axes[0].set_title("Original display")

axes[1].imshow(gray, cmap="gray", vmin=55, vmax=103)
axes[1].set_title("Contrast-adjusted display")

plt.show()