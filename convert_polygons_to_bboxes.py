#!/usr/bin/env python3
"""
convert_polygons_to_bboxes.py

Convert Roboflow polygon/segmentation-style label files to YOLO detection bbox format.

Usage:
  python convert_polygons_to_bboxes.py --datasets-dir datasets --backup-dir datasets_labels_polygon_backup --dry-run

Behavior:
- Scans <datasets_dir>/train/labels and <datasets_dir>/valid/labels (and test if present)
- For each .txt label file:
  - If a line already has 4 numbers after the class -> treated as bbox, left unchanged.
  - If a line has >=6 numbers (x1 y1 x2 y2 ...), treats as polygon points and converts to bbox by taking min/max of x and y.
- Original label files are backed up to the backup dir before overwriting.
"""

import argparse
from pathlib import Path
import shutil
import sys


def is_bbox_coords(coords):
    return len(coords) == 4


def polygon_to_bbox(coords):
    # coords: list of floats [x1,y1,x2,y2,...] (normalized 0..1)
    xs = coords[0::2]
    ys = coords[1::2]
    xmin = min(xs)
    xmax = max(xs)
    ymin = min(ys)
    ymax = max(ys)
    xc = (xmin + xmax) / 2.0
    yc = (ymin + ymax) / 2.0
    w = xmax - xmin
    h = ymax - ymin
    return xc, yc, w, h


def process_file(path: Path, out_path: Path, dry_run=False):
    changed = False
    lines_out = []
    with path.open('r', encoding='utf-8') as f:
        for ln in f:
            s = ln.strip()
            if not s:
                continue
            parts = s.split()
            cls = parts[0]
            try:
                coords = [float(x) for x in parts[1:]]
            except Exception:
                print(f'Warning: cannot parse coords in {path}: {s[:80]}', file=sys.stderr)
                continue
            if is_bbox_coords(coords):
                # already bbox
                lines_out.append(f"{cls} {coords[0]:.6f} {coords[1]:.6f} {coords[2]:.6f} {coords[3]:.6f}\n")
            else:
                if len(coords) < 6 or len(coords) % 2 != 0:
                    # unexpected format, skip
                    print(f'Warning: unexpected coords length in {path}: {len(coords)}', file=sys.stderr)
                    continue
                xc, yc, w, h = polygon_to_bbox(coords)
                lines_out.append(f"{cls} {xc:.6f} {yc:.6f} {w:.6f} {h:.6f}\n")
                changed = True

    if dry_run:
        return changed, None

    # write out
    out_path.parent.mkdir(parents=True, exist_ok=True)
    with out_path.open('w', encoding='utf-8') as f:
        f.writelines(lines_out)
    return changed, out_path


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument('--datasets-dir', type=str, default='datasets', help='datasets folder')
    parser.add_argument('--backup-dir', type=str, default='datasets_labels_polygon_backup', help='where to backup original labels')
    parser.add_argument('--dry-run', action='store_true', help='do not write files, only report')
    args = parser.parse_args()

    datasets = Path(args.datasets_dir)
    if not datasets.exists():
        print('datasets dir not found:', datasets)
        return

    label_folders = [datasets / 'train' / 'labels', datasets / 'valid' / 'labels', datasets / 'test' / 'labels']
    label_folders = [p for p in label_folders if p.exists()]
    if not label_folders:
        print('No label folders found under', datasets)
        return

    backup_root = Path(args.backup_dir)
    if not args.dry_run:
        # create backup copy of all labels
        if backup_root.exists():
            print('Backup dir already exists:', backup_root)
        else:
            print('Backing up label folders to', backup_root)
            for lf in label_folders:
                dest = backup_root / lf.relative_to(datasets)
                shutil.copytree(lf.parent, dest.parent, dirs_exist_ok=True)

    total = 0
    converted = 0
    for lf in label_folders:
        for txt in lf.rglob('*.txt'):
            total += 1
            rel = txt.relative_to(datasets)
            out_txt = txt
            changed, outp = process_file(txt, out_txt, dry_run=args.dry_run)
            if changed:
                converted += 1

    print(f'Total label files: {total}, converted (polygon->bbox) files: {converted}')


if __name__ == '__main__':
    main()
