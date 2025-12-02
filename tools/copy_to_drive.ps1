<#
copy_to_drive.ps1

Copy project dataset and optional weights to a local Google Drive (or any) folder
so it will sync to Google Drive and be available in Colab via Drive mount.

Usage examples:
  # Dry-run (show what would be copied)
  .\copy_to_drive.ps1 -Dest "C:\Users\andy0\Google Drive\My Drive\miniproj_uploads" -DryRun

  # Copy datasets and weights (actual copy)
  .\copy_to_drive.ps1 -Dest "C:\Users\andy0\Google Drive\My Drive\miniproj_uploads" -IncludeWeights

Parameters:
  -Dest: Destination folder (required). Typically your Drive sync folder: e.g. "C:\Users\<you>\Google Drive\My Drive\..."
  -IncludeWeights: also copy `runs/detect/*/weights` (recommended when pushing model to Drive)
  -DryRun: just print actions without copying
  -Force: create destination if missing
#>

param(
    [Parameter(Mandatory=$true)]
    [string]$Dest,
    [switch]$IncludeWeights = $false,
    [switch]$DryRun = $false,
    [switch]$Force = $false
)

function Resolve-PathSafe([string]$p) {
    if ($p -eq '') { return $null }
    return (Resolve-Path -Path $p -ErrorAction SilentlyContinue | Select-Object -ExpandProperty Path) -replace '\\$',''
}

$pwdRoot = (Get-Location).Path
$srcDatasets = Join-Path $pwdRoot 'datasets'
$srcRuns = Join-Path $pwdRoot 'runs'

Write-Host "Destination:" $Dest
if (-not (Test-Path $Dest)) {
    if ($Force) {
        Write-Host "Destination not found — creating: $Dest"
        if (-not $DryRun) { New-Item -ItemType Directory -Path $Dest -Force | Out-Null }
    } else {
        Write-Error "Destination not found. Use -Force to create it, or provide an existing Drive sync folder."
        exit 2
    }
}

function Copy-ItemSafe([string]$src, [string]$dst) {
    if (-not (Test-Path $src)) { Write-Warning "Source not found: $src"; return }
    Write-Host "Copying: $src -> $dst"
    if ($DryRun) { return }
    $parent = Split-Path -Path $dst -Parent
    if (-not (Test-Path $parent)) { New-Item -ItemType Directory -Path $parent -Force | Out-Null }
    Copy-Item -Path $src -Destination $dst -Recurse -Force
}

# Copy datasets/
$dstDatasets = Join-Path $Dest 'datasets'
Copy-ItemSafe -src $srcDatasets -dst $dstDatasets

if ($IncludeWeights) {
    # Copy runs/detect/*/weights if any
    $weights_glob = Join-Path $srcRuns 'detect' 
    if (Test-Path $weights_glob) {
        $run_weights = Get-ChildItem -Path $weights_glob -Directory -ErrorAction SilentlyContinue
        if ($run_weights) {
            foreach ($d in $run_weights) {
                $src_w = Join-Path $d.FullName 'weights'
                if (Test-Path $src_w) {
                    $dst_w = Join-Path $Dest (Join-Path 'runs' (Join-Path 'detect' $d.Name))
                    Copy-ItemSafe -src $src_w -dst $dst_w
                }
            }
        } else {
            Write-Warning "No runs/detect/* directories found to copy weights from."
        }
    } else {
        Write-Warning "No runs/detect directory found."
    }
}

Write-Host "Done. If this is your Google Drive sync folder, wait for Drive to finish uploading before mounting in Colab."
