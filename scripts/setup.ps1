$ErrorActionPreference = "Stop"
Set-Location (Split-Path $PSScriptRoot)
python -m venv .venv
if ($LASTEXITCODE) { throw "Python 3.11 requis" }
$python = ".\.venv\Scripts\python.exe"
& $python -m pip install -r requirements.txt
if ($LASTEXITCODE) { throw "Installation interrompue" }
foreach ($file in "scripts/check_setup.py","src/make_demo.py","src/train.py") {
    & $python $file
    if ($LASTEXITCODE) { throw "Erreur dans $file" }
}
