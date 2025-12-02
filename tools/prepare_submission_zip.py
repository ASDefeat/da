"""Create a submission ZIP that contains code and README (optionally include weights).

Usage:
    python prepare_submission_zip.py --include-weights runs/detect/train2/weights/best.pt
"""
import argparse
import os
import shutil
from zipfile import ZipFile, ZIP_DEFLATED


def parse_args():
    p = argparse.ArgumentParser()
    p.add_argument('--output', default='miniproj_submission.zip')
    p.add_argument('--include-weights', default=None, help='path to .pt to include (optional)')
    return p.parse_args()


def add_folder_to_zip(zf, folder, exclude_dirs=None):
    exclude_dirs = set(exclude_dirs or [])
    for root, dirs, files in os.walk(folder):
        # skip excluded dirs
        parts = root.split(os.sep)
        if any(p in exclude_dirs for p in parts):
            continue
        for f in files:
            path = os.path.join(root, f)
            arcname = os.path.relpath(path, start=folder)
            zf.write(path, arcname=os.path.join(os.path.basename(folder), arcname))


def main():
    args = parse_args()
    out = args.output
    print('Creating', out)
    with ZipFile(out, 'w', ZIP_DEFLATED) as zf:
        # add README
        if os.path.exists('README.md'):
            zf.write('README.md')
        # add code files (exclude datasets and runs)
        for f in ['infer_webcam.py', 'train_yolo.py', 'convert_polygons_to_bboxes.py', 'requirements.txt']:
            if os.path.exists(f):
                zf.write(f)
        # add tools folder
        if os.path.exists('tools'):
            add_folder_to_zip(zf, 'tools', exclude_dirs=['__pycache__'])
        # include weights optionally
        if args.include_weights and os.path.exists(args.include_weights):
            zf.write(args.include_weights, arcname=os.path.basename(args.include_weights))
    print('Submission zip created:', out)


if __name__ == '__main__':
    main()
