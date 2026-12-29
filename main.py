"""Vision side: counts raised fingers on a webcam and lights that many LEDs."""

import argparse

import cv2
from cvzone.HandTrackingModule import HandDetector


def parse_args():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--port", help="Arduino port, e.g. COM3 or /dev/ttyACM0 (default: auto-detect)")
    parser.add_argument("--camera", type=int, default=0, help="webcam number (default: 0)")
    parser.add_argument("--no-board", action="store_true", help="run the camera part without an Arduino")
    return parser.parse_args()


def count_fingers(detector, hands):
    """Number of raised fingers on the first hand, or 0 if no hand is visible."""
    if not hands:
        return 0
    return sum(detector.fingersUp(hands[0]))


def main():
    args = parse_args()

    controller = None
    if not args.no_board:
        from controller import LedController
        controller = LedController(args.port)

    video = cv2.VideoCapture(args.camera)
    try:
        if not video.isOpened():
            raise SystemExit("Could not open the webcam. Try --camera 1.")
        detector = HandDetector(detectionCon=0.8, maxHands=1)

        while True:
            ok, frame = video.read()
            if not ok:
                print("Lost the webcam.")
                break

            frame = cv2.flip(frame, 1)  # mirror, so it feels natural
            hands, frame = detector.findHands(frame)
            count = count_fingers(detector, hands)

            if controller:
                controller.show(count)

            cv2.putText(frame, f"Finger count: {count}", (20, 460),
                        cv2.FONT_HERSHEY_COMPLEX, 1, (255, 255, 255), 1, cv2.LINE_AA)
            cv2.imshow("Gesture LED Controller (press q to quit)", frame)
            if cv2.waitKey(1) & 0xFF == ord("q"):
                break
    finally:
        video.release()
        cv2.destroyAllWindows()
        if controller:
            controller.close()


if __name__ == "__main__":
    main()
