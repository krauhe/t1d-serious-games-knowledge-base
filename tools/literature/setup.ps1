# Opret et isoleret lokalt konverteringsmiljø uden for repository og Dropbox.
# Python kan angives eksplicit; ingen systeminstallation eller artikelupload udføres.
param(
    [Parameter(Mandatory=$true)][string]$Python,
    [string]$RuntimeRoot = (Join-Path $env:USERPROFILE '.cache\t1d-literature')
)
$ErrorActionPreference = 'Stop'
$venvPath = Join-Path $RuntimeRoot 'venv'
if (-not (Test-Path -LiteralPath (Join-Path $venvPath 'Scripts\python.exe'))) {
    & $Python -m venv $venvPath
    if ($LASTEXITCODE -ne 0) { throw 'Could not create the isolated environment.' }
}
$conversionPython = Join-Path $venvPath 'Scripts\python.exe'
# Older bundled pip rejects underscore/hyphen-normalised wheel names and falls
# back to source builds on the CUDA-only index. Update only this isolated venv.
& $conversionPython -m pip install --disable-pip-version-check --upgrade 'pip>=25,<27'
if ($LASTEXITCODE -ne 0) { throw 'Isolated pip update failed.' }
# CUDA 12.8-pakken understøtter RTX 50-serien; drivere ændres ikke af dette script.
& $conversionPython -m pip install --disable-pip-version-check 'torch==2.11.0' 'torchvision==0.26.0' --index-url https://download.pytorch.org/whl/cu128
if ($LASTEXITCODE -ne 0) { throw 'GPU dependency installation failed.' }
& $conversionPython -m pip install --disable-pip-version-check -r (Join-Path $PSScriptRoot 'requirements.txt')
if ($LASTEXITCODE -ne 0) { throw 'Document dependency installation failed.' }
& $conversionPython -c 'import torch; print(torch.__version__); print("CUDA:", torch.cuda.is_available()); print(torch.cuda.get_device_name(0) if torch.cuda.is_available() else "CPU fallback")'
if ($LASTEXITCODE -ne 0) { throw 'Runtime verification failed.' }
Write-Output "Python: $conversionPython"
