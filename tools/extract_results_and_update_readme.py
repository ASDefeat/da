"""Extract training results (results.csv, args.yaml) and append a summary into README.md

Run this in your environment where `runs/` exists (e.g., Colab after training or local if runs/ present).
"""
import glob
import os
import pandas as pd


def find_results_csv():
    cands = glob.glob('runs/**/results.csv', recursive=True)
    return cands[0] if cands else None


def find_args_yaml():
    cands = glob.glob('runs/**/args.yaml', recursive=True)
    return cands[0] if cands else None


def summarize_results(csv_path):
    df = pd.read_csv(csv_path)
    # Try to extract common metrics if present
    summary = {}
    # columns might include: 'precision', 'recall', 'mAP_0.5', 'mAP_0.5:0.95', 'f1'
    for key in ['precision', 'recall', 'mAP_0.5', 'mAP_0.5:0.95', 'f1']:
        if key in df.columns:
            summary[key] = df[key].iloc[-1]
    return summary


def append_to_readme(summary, args_yaml=None):
    readme = 'README.md'
    lines = []
    if os.path.exists(readme):
        with open(readme, 'r', encoding='utf8') as f:
            lines = f.read().splitlines()
    lines.append('\n**Auto-generated training summary**\n')
    if args_yaml:
        lines.append(f'- Training args file: `{args_yaml}`')
    for k, v in summary.items():
        lines.append(f'- {k}: {v:.4f}')
    with open(readme, 'w', encoding='utf8') as f:
        f.write('\n'.join(lines))
    print('Appended training summary to README.md')


def main():
    csv = find_results_csv()
    if not csv:
        print('No results.csv found under runs/. Run training or copy results.csv into runs/...')
        return
    print('Using', csv)
    summary = summarize_results(csv)
    args_yaml = find_args_yaml()
    append_to_readme(summary, args_yaml=args_yaml)


if __name__ == '__main__':
    main()
