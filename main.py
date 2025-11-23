import cv2
from deepface import DeepFace
import random

# Synthetic emotion-emoji mapping
emotion_emoji_map = {
    'happy': ['😀', '😃', '😄', '😁', '😊'],
    'sad': ['😞', '😟', '🙁', '😔', '😢'],
    'angry': ['😠', '😡', '🤬', '👿', '💢'],
    'neutral': ['😐', '😶', '🙄', '🤔', '🤫'],
    'surprise': ['😮', '😲', '😳', '🤯', '😵'],
    'disgust': ['🤢', '🤮', '😖', '😫', '😨'],
    'fear': ['😨', '😱', '😰', '😥', '😓']
}

def main():
    # Initialize the video capture
    video_capture = cv2.VideoCapture(0) # Use 0 for the default camera

    if not video_capture.isOpened():
        print("Error: Could not open video stream.")
        return

    while True:
        # Capture frame-by-frame
        ret, frame = video_capture.read()

        if not ret:
            print("Error: Could not read frame.")
            break

        try:
            # Analyze the frame with DeepFace
            analysis = DeepFace.analyze(frame, actions=['emotion'], silent=True, enforce_detection=False)

            # Iterate through detected faces
            if isinstance(analysis, list): # Handle multiple faces
                for face in analysis:
                    dominant_emotion = face['dominant_emotion']
                    x, y, w, h = face['region']['x'], face['region']['y'], face['region']['w'], face['region']['h']

                    # Get a random emoji for the dominant emotion
                    emoji = random.choice(emotion_emoji_map.get(dominant_emotion, ['❓'])) # Default to '?' if emotion not found

                    # Overlay the emoji on the face
                    cv2.putText(frame, emoji, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)
            else: # Handle single face or no face
                dominant_emotion = analysis['dominant_emotion']
                x, y, w, h = analysis['region']['x'], analysis['region']['y'], analysis['region']['w'], analysis['region']['h']

                # Get a random emoji for the dominant emotion
                emoji = random.choice(emotion_emoji_map.get(dominant_emotion, ['❓'])) # Default to '?' if emotion not found

                # Overlay the emoji on the face
                cv2.putText(frame, emoji, (x, y - 10), cv2.FONT_HERSHEY_SIMPLEX, 1, (0, 255, 0), 2, cv2.LINE_AA)


        except Exception as e:
            print(f"Error during analysis: {e}")

        # Display the resulting frame
        cv2.imshow('Emoji-fy', frame)

        # Press 'q' to exit
        if cv2.waitKey(1) & 0xFF == ord('q'):
            break

    # When everything done, release the capture
    video_capture.release()
    cv2.destroyAllWindows()

if __name__ == "__main__":
    main()