import argparse
from ultralytics import YOLO

def main():
    p = argparse.ArgumentParser()
    p.add_argument("--weights", type=str, required=True)
    p.add_argument("--source", type=str, required=True, help="image folder / image / video")
    p.add_argument("--conf", type=float, default=0.25)
    p.add_argument("--save", action="store_true", help="save predictions")
    args = p.parse_args()

    model = YOLO(args.weights)
    model.predict(source=args.source, conf=args.conf, save=args.save)

if __name__ == "__main__":
    main()
