import os
import random
from pathlib import Path

import numpy as np
import torch

PROJECT_ROOT = Path(__file__).resolve().parent.parent

IN_COLAB = "COLAB_RELEASE_TAG" in os.environ
DRIVE_DIR = Path("/content/drive/MyDrive/mars-terrain-classifier")
DRIVE_MOUNTED = IN_COLAB and Path("/content/drive/MyDrive").is_dir()


DATA_DIR = Path(os.environ.get("MARS_DATA_DIR", Path("/content/data") if IN_COLAB else PROJECT_ROOT / "data"))
WORK_DIR = Path(os.environ.get("MARS_WORK_DIR", DRIVE_DIR if DRIVE_MOUNTED else PROJECT_ROOT))

ROOT = DATA_DIR / "hirise-map-proj-v3_2"
IMG_DIR = ROOT / "map-proj-v3_2"

LABELS = ROOT / "labels-map-proj_v3_2_train_val_test.txt"
CLASSMAP = ROOT / "landmarks_map-proj-v3_2_classmap.csv"

OUT = WORK_DIR / "outputs"
RUNS = WORK_DIR / "runs"
OUT.mkdir(parents=True, exist_ok=True)

SEED = 42
NUM_CLASSES = 8
IMG_SIZE = 224
BATCH_SIZE = 64
NUM_WORKERS = 2
DEVICE = torch.device("cuda" if torch.cuda.is_available() else "cpu")


def seed_everything(seed: int = SEED) -> None:
    random.seed(seed)
    np.random.seed(seed)
    torch.manual_seed(seed)


if __name__ == "__main__":
    print(f"IN_COLAB={IN_COLAB}  DRIVE_MOUNTED={DRIVE_MOUNTED}  DEVICE={DEVICE}")
    for name, p in [("IMG_DIR", IMG_DIR), ("LABELS", LABELS), ("CLASSMAP", CLASSMAP), ("OUT", OUT), ("RUNS", RUNS)]:
        print(f"{name:8} {'ok ' if p.exists() else '-- '} {p}")
