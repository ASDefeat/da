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
    return parser.parse_args()


def main():
    args = parse_args()
    print(f'Training with data={args.data}, model={args.model}, epochs={args.epochs}, imgsz={args.imgsz}, lr={args.lr}, batch={args.batch}')

    model = YOLO(args.model)
    model.train(data=args.data, epochs=args.epochs, imgsz=args.imgsz, lr0=args.lr, batch=args.batch)


if __name__ == '__main__':
    main()
