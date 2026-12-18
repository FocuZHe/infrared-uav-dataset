# SPDX-License-Identifier: AGPL-3.0-only
import argparse
from pathlib import Path
from ultralytics import YOLO


def main():
    parser = argparse.ArgumentParser(description='Fine-tune with the GPU-stage experiment settings')
    parser.add_argument('--weights', default=str(Path(__file__).resolve().parent / 'models/best.pt'))
    parser.add_argument('--data', default=str(Path(__file__).resolve().parent / 'datasets/data.yaml'), help='YOLO YAML with independently prepared splits')
    parser.add_argument('--device', default='0')
    parser.add_argument('--epochs', type=int, default=17)
    args = parser.parse_args()
    data = Path(args.data).resolve()
    if data == Path(__file__).resolve().parent / 'datasets/data.yaml':
        if not (data.parent / 'images/val').is_dir() or not (data.parent / 'labels/val').is_dir():
            parser.error('Add independent validation data under datasets/images/val and datasets/labels/val, or use --data with your own YAML.')
    YOLO(args.weights).train(data=args.data, device=args.device, epochs=args.epochs,
        imgsz=512, batch=8, freeze=10, workers=4, optimizer='AdamW',
        lr0=0.00015, lrf=0.15, warmup_epochs=0.3, warmup_bias_lr=0.0,
        mosaic=0.0, mixup=0.0, copy_paste=0.0, scale=0.2,
        hsv_h=0.0, hsv_s=0.0, hsv_v=0.05, amp=False, plots=False,
        seed=42, project='runs', name='expanded', exist_ok=False,
        save=True, save_period=-1, resume=False)


if __name__ == '__main__':
    main()
