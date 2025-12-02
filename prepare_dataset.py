#!/usr/bin/env python3
"""
prepare_dataset.py

Usage:
  python prepare_dataset.py --src raw_dataset --dest datasets --val-ratio 0.2

Expected input layout (src):
  raw_dataset/
    rock/
      img001.jpg
      img001.txt   # optional YOLO bbox label
    paper/
    scissors/

This script copies images into the YOLOv8-style layout:
  datasets/images/train, datasets/images/val
  datasets/labels/train, datasets/labels/val

If .txt label files with the same basename exist, they are copied alongside images.
"""

import argparse
import os
import random
import shutil
from pathlib import Path


IMG_EXTS = {'.jpg', '.jpeg', '.png', '.bmp', '.tif', '.tiff'}


def find_image_files(folder: Path):
    return [p for p in folder.iterdir() if p.suffix.lower() in IMG_EXTS and p.is_file()]


def ensure_dir(p: Path):
    p.mkdir(parents=True, exist_ok=True)


def copy_file(src: Path, dst: Path):
    ensure_dir(dst.parent)
    shutil.copy2(src, dst)


def prepare(src: Path, dest: Path, val_ratio: float = 0.2, seed: int = 42):
    random.seed(seed)
    src = Path(src)
    dest = Path(dest)

    # detect classes as subdirectories of src
    classes = [d.name for d in src.iterdir() if d.is_dir()]
    classes.sort()
    if not classes:
        raise SystemExit(f'No class subfolders found in {src}')

    print('Detected classes:', classes)

    imgs_train = dest / 'images' / 'train'
    imgs_val = dest / 'images' / 'val'
    labels_train = dest / 'labels' / 'train'
    labels_val = dest / 'labels' / 'val'

    for c in classes:
        src_c = src / c
        files = find_image_files(src_c)
        if not files:
            print(f'Warning: no images found for class {c} in {src_c}')
            continue
        random.shuffle(files)
        n_val = int(len(files) * val_ratio)
        val_files = files[:n_val]
        train_files = files[n_val:]

        # copy train
        for f in train_files:
            dst_img = imgs_train / c / f.name
            copy_file(f, dst_img)
            label_src = f.with_suffix('.txt')
            if label_src.exists():
                copy_file(label_src, labels_train / c / label_src.name)

        # copy val
        for f in val_files:
            dst_img = imgs_val / c / f.name
            copy_file(f, dst_img)
            label_src = f.with_suffix('.txt')
            if label_src.exists():
                copy_file(label_src, labels_val / c / label_src.name)

    # create data.yaml at repo root (relative paths)
    data_yaml = Path('data.yaml')
    names = classes
    data_content = (
        f"train: {dest / 'images' / 'train'}\n"
        f"val: {dest / 'images' / 'val'}\n"
        f"\nnc: {len(names)}\n"
        f"names: {names}\n"
    )
    data_yaml.write_text(data_content)
    print('Wrote data.yaml ->', data_yaml)

    # summary
    def count_files(p: Path):
        return sum(1 for _ in p.rglob('*') if _.suffix.lower() in IMG_EXTS)

    print('Summary:')
    print('  train images:', count_files(imgs_train))
    print('  val images:', count_files(imgs_val))
    print('  classes:', names)


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--src', type=str, default='raw_dataset', help='source folder with class subfolders')
    parser.add_argument('--dest', type=str, default='datasets', help='destination datasets folder')
    parser.add_argument('--val-ratio', type=float, default=0.2, help='validation split ratio')
    parser.add_argument('--seed', type=int, default=42, help='random seed')
    args = parser.parse_args()

    prepare(Path(args.src), Path(args.dest), val_ratio=args.val_ratio, seed=args.seed)


if __name__ == '__main__':
    main()
