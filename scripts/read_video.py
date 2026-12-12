import cv2 as cv

capture = cv.VideoCapture('media/cat_dog_video.mp4')

while True:
    ret, frame = capture.read()
    if not ret:
        break
    cv.imshow('cat_dog_video', frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

# Get total number of frames, FPS & frame size in the video
total_frames = int(capture.get(cv.CAP_PROP_FRAME_COUNT))
frames_per_second = int(capture.get(cv.CAP_PROP_FPS))
frame_size = (int(capture.get(cv.CAP_PROP_FRAME_WIDTH)), int(capture.get(cv.CAP_PROP_FRAME_HEIGHT)))

print(f'Total number of frames in the video: {total_frames}')
print(f'Frames per second: {frames_per_second}')
print(f'Frame size: {frame_size[0]}x{frame_size[1]}')

capture.release()
cv.destroyAllWindows()

