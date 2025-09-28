import cv2
import os
import glob

from pathlib import Path
def create_timelapse_video(input_video_path, output_video_path, output_images_dir, frame_interval, fps):
    """
    Creates a time-lapse video by extracting frames at a specific interval and
    stitching them back into a new video.
    
    Args:
        input_video_path (str): Path to the source video file.
        output_video_path (str): Path to save the resulting time-lapse video.
        output_images_dir (str): Directory to temporarily store the extracted frames.
        frame_interval (int): The interval at which to save frames (e.g., 30 for 1/30th fps).
        fps (int): The frames per second for the output video.
    """
    
    # --- Step 1: Extract frames ---
    print("Extracting frames...")
    cap = cv2.VideoCapture(input_video_path)
    if not cap.isOpened():
        raise Exception(f"Error opening video file: {input_video_path}")
    os.makedirs(output_images_dir, exist_ok=True)

    frame_count = 0
    saved_frame_count = 0
    
    while True:
        ret, frame = cap.read()
        if not ret:
            break
        
        if frame_count % frame_interval == 0:
            frame_filename = f"frame_{saved_frame_count:05d}.png"
            output_file = os.path.join(output_images_dir, frame_filename)
            cv2.imwrite(output_file, frame)
            saved_frame_count += 1
            print(frame_count)
        
        frame_count += 1
    
    cap.release()
    print(f"Extracted {saved_frame_count} frames.")
    
    # --- Step 2: Create video from extracted frames ---
    print("Creating video from frames...")
    img_files = sorted(glob.glob(os.path.join(output_images_dir, "*.png")))
    
    if not img_files:
        print("No images found to create video.")
        return

    first_image = cv2.imread(img_files[0])
    height, width, _ = first_image.shape
    size = (width, height)
    
    fourcc = cv2.VideoWriter_fourcc(*'mp4v')
    out = cv2.VideoWriter(output_video_path, fourcc, fps, size)
    
    for img_file in img_files:
        img = cv2.imread(img_file)
        out.write(img)
    
    out.release()
    print(f"Time-lapse video saved successfully at {output_video_path}")
    
    # --- Step 3 (Optional): Clean up temporary images ---
    # --- Step 3 (Optional): Clean up temporary images ---
    for img_file in img_files:
        if os.path.exists(img_file):
            os.remove(img_file)

    if os.path.exists(output_images_dir) and not os.listdir(output_images_dir):
        os.rmdir(output_images_dir)

    print("Cleaned up temporary image folder.")


# Example usage with the specific parameters from your question
input_video = Path(r"C:\Users\HP\Desktop\video1to50\20240720_073759_tp00076.mp4")  # Replace with your video file
output_video = 'timelapse_1_minute.mp4'
temp_frames_folder = 'temp_frames'
frame_skip = 30  # Take 1 frame every 30
output_fps = 30 # Playback at 30 fps

# Run the process
create_timelapse_video(input_video, output_video, temp_frames_folder, frame_skip, output_fps)
