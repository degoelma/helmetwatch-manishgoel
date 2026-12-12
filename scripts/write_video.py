import cv2 as cv

capture = cv.VideoCapture('media/cat_dog_video.mp4')

# Get total number of frames, FPS & frame size in the video
total_frames = int(capture.get(cv.CAP_PROP_FRAME_COUNT))
frames_per_second = int(capture.get(cv.CAP_PROP_FPS))
frame_size = (int(capture.get(cv.CAP_PROP_FRAME_WIDTH)), int(capture.get(cv.CAP_PROP_FRAME_HEIGHT)))

print(f'Total number of frames in the video: {total_frames}')
print(f'Frames per second: {frames_per_second}')
print(f'Frame size: {frame_size[0]}x{frame_size[1]}')

fourcc = cv.VideoWriter_fourcc(*'mp4v')
out = cv.VideoWriter('media/cat_dog_video_output.mp4', fourcc, frames_per_second, frame_size)

while True:
    ret, frame = capture.read()
    if not ret:
        break

    # Calculate the timestamp for the current frame
    frame_number = int(capture.get(cv.CAP_PROP_POS_FRAMES))
    time_in_seconds = frame_number / frames_per_second
    
    hours = int(time_in_seconds // 3600)
    minutes = int((time_in_seconds % 3600) // 60)
    seconds = int(time_in_seconds % 60)
    timestamp = f'{hours:02}:{minutes:02}:{seconds:02}'
    
    # Draw rectangle on the frame
    cv.rectangle(frame, (400, 550), (650, 650), (0, 255, 0), 3)

    # Add frame number and timestamp text to the frame
    cv.putText(frame, f"Frame: {frame_number}", (420, 580), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)
    cv.putText(frame, f"Time: {timestamp}", (420, 620), cv.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2)

    out.write(frame)
    cv.imshow('cat_dog_video', frame)

    if cv.waitKey(1) & 0xFF == ord('q'):
        break

capture.release()
out.release()

cv.destroyAllWindows()

