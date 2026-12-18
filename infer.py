# SPDX-License-Identifier: AGPL-3.0-only
import argparse
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description='Infrared UAV inference')
    parser.add_argument('--weights', default=str(Path(__file__).resolve().parent / 'weights/best.pt'))
    parser.add_argument('--source', required=True)
    parser.add_argument('--conf', type=float, default=0.25)
    parser.add_argument('--device', default='cpu')
    args = parser.parse_args()
    if not 0 <= args.conf <= 1:
        parser.error('--conf must be between 0 and 1')
    for _ in YOLO(args.weights).predict(source=args.source, conf=args.conf,
            imgsz=512, device=args.device, save=True, stream=True):
        pass


if __name__ == '__main__':
    main()
