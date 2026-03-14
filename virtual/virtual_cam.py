import argparse
from pathlib import Path

import cv2
import pyvirtualcam


FMT_MAP = {
    "rgb": pyvirtualcam.PixelFormat.RGB,
    "bgr": pyvirtualcam.PixelFormat.BGR,
    "rgba": pyvirtualcam.PixelFormat.RGBA,
}


def main() -> None:
    parser = argparse.ArgumentParser(description="Play a local video to a virtual camera.")
    parser.add_argument(
        "video",
        nargs="?",
        default="video.mp4",
        help="Path to input video file (default: video.mp4 in current folder).",
    )
    parser.add_argument("--width", type=int, default=1280, help="Output width for virtual camera.")
    parser.add_argument("--height", type=int, default=720, help="Output height for virtual camera.")
    parser.add_argument("--fps", type=float, default=30, help="Output FPS for virtual camera.")
    parser.add_argument(
        "--fmt",
        choices=sorted(FMT_MAP.keys()),
        default="rgb",
        help="Pixel format sent to UnityCapture (try rgb first, then rgba).",
    )
    parser.add_argument(
        "--device",
        default="Unity Video Capture",
        help="UnityCapture device name.",
    )
    parser.add_argument(
        "--preview",
        action="store_true",
        help="Show local preview window.",
    )
    parser.add_argument(
        "--probe",
        action="store_true",
        help="Probe UnityCapture with rgb/bgr/rgba and print which open successfully.",
    )
    args = parser.parse_args()

    if args.probe:
        for name, fmt in FMT_MAP.items():
            try:
                with pyvirtualcam.Camera(
                    width=int(args.width),
                    height=int(args.height),
                    fps=float(args.fps),
                    backend="unitycapture",
                    device=args.device,
                    fmt=fmt,
                ) as cam:
                    print(f"[OK] fmt={name} device={cam.device} native_fmt={cam.native_fmt}")
            except RuntimeError as exc:
                print(f"[FAIL] fmt={name}: {exc}")
        return

    video_path = Path(args.video)
    cap = None
    if not video_path.exists() and args.video == "video.mp4":
        fallback = Path("virtual.mp4")
        if fallback.exists():
            video_path = fallback

    if not video_path.exists():
        raise FileNotFoundError(
            f"Video not found: {video_path}. Pass a file explicitly, e.g. `python virtual_cam.py virtual.mp4`."
        )

    cap = cv2.VideoCapture(str(video_path))
    if not cap.isOpened():
        raise RuntimeError(f"Could not open video: {video_path}")

    width = int(args.width)
    height = int(args.height)
    fps = float(args.fps)
    fmt = FMT_MAP[args.fmt]

    try:
        cam_ctx = pyvirtualcam.Camera(
            width=width,
            height=height,
            fps=fps,
            backend="unitycapture",
            device=args.device,
            fmt=fmt,
        )
    except RuntimeError as exc:
        if cap is not None:
            cap.release()
        raise RuntimeError(
            "UnityCapture backend selected, but no UnityCapture camera is registered.\n"
            "Install it from: UnityCapture-master\\UnityCapture-master\\Install\\Install.bat (relative to project root)\n"
            "Then rerun this script."
        ) from exc

    with cam_ctx as cam:
        print(f"Virtual camera started: {cam.device}")
        print(f"Streaming source: {video_path}")
        print(f"Output mode: {width}x{height} @ {fps:.2f} FPS")
        print(f"Requested fmt: {args.fmt} | Native fmt: {cam.native_fmt}")

        while True:
            ret, frame = cap.read()  # type: ignore[union-attr]
            if not ret:
                cap.set(cv2.CAP_PROP_POS_FRAMES, 0)  # type: ignore[union-attr]
                continue

            if frame.shape[1] != width or frame.shape[0] != height:
                frame = cv2.resize(frame, (width, height), interpolation=cv2.INTER_AREA)

            if args.fmt == "rgb":
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGB)
            elif args.fmt == "rgba":
                frame = cv2.cvtColor(frame, cv2.COLOR_BGR2RGBA)
            else:
                # bgr expects source as-is
                pass

            if args.preview:
                preview = frame if frame.shape[-1] == 3 else cv2.cvtColor(frame, cv2.COLOR_RGBA2BGR)
                cv2.imshow("virtual_cam preview (q to quit)", preview)
                if cv2.waitKey(1) & 0xFF == ord("q"):
                    break

            cam.send(frame)
            cam.sleep_until_next_frame()

    if cap is not None:
        cap.release()
    if args.preview:
        cv2.destroyAllWindows()


if __name__ == "__main__":
    main()
