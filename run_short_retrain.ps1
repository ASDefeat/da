<#
run_short_retrain.ps1

Run a short sanity retrain locally using the project's `train_yolo.py`.

Usage (PowerShell):
  cd C:\miniproj
  .\run_short_retrain.ps1 -Epochs 5 -Batch 8 -ImgSize 640 -Model yolov8n.pt

Defaults are conservative for a quick check. Adjust parameters as needed.
#>

param(
    [int]$Epochs = 5,
    [int]$Batch = 8,
    [int]$ImgSize = 640,
    [string]$Model = "yolov8n.pt",
    [string]$Data = "datasets/data.yaml"
)

Write-Host "Starting short retrain with settings: Epochs=$Epochs, Batch=$Batch, ImgSize=$ImgSize, Model=$Model"

if (-not (Test-Path $Data)) {
    Write-Error "Data file not found: $Data. Check your datasets/data.yaml"
    exit 1
}

if (-not (Get-Command python -ErrorAction SilentlyContinue)) {
    Write-Error "Python not found in PATH. Activate your environment or install Python."
    exit 2
}

# Show environment summary
python - <<'PY'
import sys, torch
print('Python', sys.version.splitlines()[0])
print('Torch:', getattr(torch, '__version__', 'not installed'))
print('CUDA available:', torch.cuda.is_available())
print('CUDA device count:', torch.cuda.device_count())
PY

Write-Host "Running: python .\train_yolo.py --data $Data --model $Model --epochs $Epochs --imgsz $ImgSize --batch $Batch"

python .\train_yolo.py --data $Data --model $Model --epochs $Epochs --imgsz $ImgSize --batch $Batch

if ($LASTEXITCODE -ne 0) {
    Write-Error "Training script exited with code $LASTEXITCODE"
    exit $LASTEXITCODE
}

Write-Host "Short retrain finished. Check runs/detect/ for outputs (weights, results.csv, charts)."
