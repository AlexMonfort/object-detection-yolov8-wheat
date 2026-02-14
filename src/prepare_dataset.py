import argparse
from pathlib import Path

def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("--raw_dir", type=str, default="data/raw", help="Kaggle raw dataset folder")
    parser.add_argument("--out_dir", type=str, default="data/processed", help="YOLO formatted dataset output")
    parser.add_argument("--seed", type=int, default=42)
    args = parser.parse_args()

    raw_dir = Path(args.raw_dir)
    out_dir = Path(args.out_dir)

    # TODO:
    # 1) Llegir anotacions (depèn del format que descarreguis de Kaggle)
    # 2) Split train/val/test
    # 3) Copiar imatges a out_dir/images/{train,val,test}
    # 4) Escriure labels YOLO a out_dir/labels/{train,val,test}
    # 5) Crear data/dataset.yaml

    print("Skeleton ready. Next: implement conversion to YOLO format for your downloaded Kaggle structure.")
    print(f"raw_dir={raw_dir.resolve()}")
    print(f"out_dir={out_dir.resolve()}")

if __name__ == "__main__":
    main()
