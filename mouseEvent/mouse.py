import cv2

# Global list to store y-coordinates of lines
line_positions = []

# Define the mouse callback function
def mouse_callback(event, x, y, flags, param):
    if event == cv2.EVENT_MOUSEMOVE:
        print(f"Mouse moved to: [{x}, {y}]")
    elif event == cv2.EVENT_LBUTTONDOWN:
        print(f"Left button clicked at: [{x}, {y}]")
        line_positions.append(y)  # Store the y-position to draw horizontal line
    elif event == cv2.EVENT_RBUTTONDOWN:
        print(f"Right button clicked at: [{x}, {y}]")

def main():
    cap = cv2.VideoCapture(r"D:\Example-Train-video\R-A-2.mp4")
    if not cap.isOpened():
        print("Error: Could not open video stream or file.")
        return

    window_name = "Video Feed with Mouse Tracking"
    cv2.namedWindow(window_name)
    cv2.setMouseCallback(window_name, mouse_callback)
    print(f"Mouse callback registered for window: {window_name}")

    # Initial horizontal lines
    line = 347

    while True:
        ret, frame = cap.read()
        if not ret:
            print("Error reading frame.")
            break

        frame = cv2.resize(frame, (1480, 720))

          # --- Draw Lines on Frame ---
        cv2.line(frame, (0, line), (frame.shape[1], line), (0, 255, 0), 2)
        # Draw the initial horizontal line

        # # Draw horizontal lines at each y position stored from clicks
        # for y in line_positions:
        #     cv2.line(frame, (0, y), (frame.shape[1], y), (0, 255, 255), 2)

        cv2.imshow(window_name, frame)
        if cv2.waitKey(1) & 0xFF == 27:  # ESC key
            break

    cap.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()
