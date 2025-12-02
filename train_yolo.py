import argparse
from ultralytics import YOLO


def parse_args():
    parser = argparse.ArgumentParser(description='YOLOv8 fine-tuning helper')
    parser.add_argument('--data', type=str, required=True, help='path to data.yaml')
    parser.add_argument('--model', type=str, default='yolov8n.pt', help='pretrained model')
    parser.add_argument('--epochs', type=int, default=50)
    parser.add_argument('--imgsz', type=int, default=640)
    parser.add_argument('--lr', type=float, default=0.01)
    parser.add_argument('--batch', type=int, default=16)
    parser.add_argument('--device', type=str, default=None, help='device to use, e.g. 0 or cpu')
    return parser.parse_args()


def main():
    args = parse_args()
    print(f'Training with data={args.data}, model={args.model}, epochs={args.epochs}, imgsz={args.imgsz}, lr={args.lr}, batch={args.batch}, device={args.device}')

    model = YOLO(args.model)
    # pass device through if provided (Ultralytics accepts device as int or 'cpu')
    train_kwargs = dict(data=args.data, epochs=args.epochs, imgsz=args.imgsz, lr0=args.lr, batch=args.batch)
    if args.device is not None:
        train_kwargs['device'] = args.device
    model.train(**train_kwargs)


if __name__ == '__main__':
    main()
