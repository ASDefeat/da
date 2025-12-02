#!/usr/bin/env python3
"""Webcam demo for YOLOv8 best weights.

Usage examples:
  python infer_webcam.py --weights runs/detect/train2/weights/best.pt --conf 0.4 --device 0
  python infer_webcam.py --weights /content/drive/MyDrive/miniproj_best.pt --device cpu

This script uses Ultralitycs YOLO model.predict with stream=True for real-time inference.
"""
import argparse
import time
import os
import sys

try:
    from ultralytics import YOLO
except Exception:
    print('Error: ultralytics is not installed. Run `pip install -U ultralytics`')
    raise

import cv2
import glob


def find_default_weights():
    # common default path used in this project
    candidates = [
        'runs/detect/train2/weights/best.pt',
        'runs/detect/train/weights/best.pt',
        'runs/train/exp/weights/best.pt',
    ]
    for p in candidates:
        if os.path.exists(p):
            return p
    # fallback: any .pt under runs/
    found = glob.glob('runs/**/weights/*.pt', recursive=True)
    return found[0] if found else None


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--weights', type=str, default=None, help='path to .pt weights')
    p.add_argument('--source', type=str, default='0',
                   help="video source: '0' for webcam, or path to video/image folder/file")
    p.add_argument('--conf', type=float, default=0.35, help='confidence threshold')
    p.add_argument('--device', type=str, default='0', help="device: 'cpu' or GPU id like '0'")
    p.add_argument('--imgsz', type=int, default=640, help='inference image size')
    p.add_argument('--save', action='store_true', help='save demo to demo_output.mp4')
    return p.parse_args()


def main():
    args = parse_args()
    weights = args.weights or find_default_weights()
    if not weights or not os.path.exists(weights):
        print('Weights not found. Provide --weights or place best.pt under runs/...')
        sys.exit(1)

    print('Using weights:', weights)
    print('Device:', args.device, 'Conf:', args.conf, 'Imgsz:', args.imgsz, 'Source:', args.source)

    model = YOLO(weights)

    # OpenCV video writer if saving
    writer = None
    out_path = 'demo_output.mp4'

    # class name mapping (modify to your class names)
    CLASS_NAMES = ['paper', 'rock', 'scissors']

    try:
        # Decide source: webcam int or path
        source = args.source
        try:
            # if user passed numeric string like '0'
            src_val = int(source)
            source_param = src_val
        except Exception:
            source_param = source  # path or pattern

        # Use model.predict stream mode for webcam or video
        stream = model.predict(source=source_param, conf=args.conf, imgsz=args.imgsz, device=args.device, stream=True)
        prev_time = time.time()
        for result in stream:
            # result.orig_img is numpy array BGR
            frame = result.orig_img
            if frame is None:
                continue

            # draw boxes
            if hasattr(result, 'boxes') and result.boxes is not None and len(result.boxes) > 0:
                try:
                    xyxy = result.boxes.xyxy.cpu().numpy()
                    confs = result.boxes.conf.cpu().numpy()
                    classes = result.boxes.cls.cpu().numpy().astype(int)
                except Exception:
                    # fallback: try converting without .cpu() (if already numpy)
                    xyxy = result.boxes.xyxy.numpy()
                    confs = result.boxes.conf.numpy()
                    classes = result.boxes.cls.numpy().astype(int)

                for (x1, y1, x2, y2), c, conf in zip(xyxy, classes, confs):
                    x1, y1, x2, y2 = int(x1), int(y1), int(x2), int(y2)
                    cv2.rectangle(frame, (x1, y1), (x2, y2), (0, 255, 0), 2)
                    # map class id to name if available
                    cls_name = CLASS_NAMES[c] if 0 <= c < len(CLASS_NAMES) else str(int(c))
                    label = f'{cls_name} {conf:.2f}'
                    cv2.putText(frame, label, (x1, max(15, y1 - 5)), cv2.FONT_HERSHEY_SIMPLEX, 0.5, (255,255,255), 1)

            # FPS
            now = time.time()
            fps = 1.0 / (now - prev_time + 1e-6)
            prev_time = now
            cv2.putText(frame, f'FPS: {fps:.1f}', (10,30), cv2.FONT_HERSHEY_SIMPLEX, 0.8, (0,255,0), 2)

            cv2.imshow('YOLOv8 Webcam Demo', frame)

            if args.save:
                if writer is None:
                    h, w = frame.shape[:2]
                    writer = cv2.VideoWriter(out_path, cv2.VideoWriter_fourcc(*'mp4v'), 20, (w, h))
                writer.write(frame)

            if cv2.waitKey(1) & 0xFF == ord('q'):
                break

    except KeyboardInterrupt:
        print('Interrupted by user')
    except Exception as e:
        print('Runtime error during webcam inference:', e)
    finally:
        if writer is not None:
            writer.release()
            print('Saved demo video to', out_path)
        cv2.destroyAllWindows()


if __name__ == '__main__':
    main()
import argparse
from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(description='YOLOv8 webcam inference')
    parser.add_argument('--weights', type=str, required=True, help='path to weights .pt')
    parser.add_argument('--source', type=str, default='0', help='video source (0 for webcam)')
    parser.add_argument('--conf', type=float, default=0.6, help='confidence threshold')
    return parser.parse_args()


def main():
    args = parse_args()
    print(f'Loading weights={args.weights}, source={args.source}, conf={args.conf}')

    model = YOLO(args.weights)
    # stream=True keeps frames showing in a window; show=True displays boxes
    model.predict(source=args.source, show=True, conf=args.conf, stream=True)


if __name__ == '__main__':
    main()
