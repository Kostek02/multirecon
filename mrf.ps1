# Single optional entry for MultiRecon. Canonical API remains setup.py console scripts.
param(
    [Parameter(Position = 0)]
    [string]$Cmd = "help",
    [Parameter(ValueFromRemainingArguments = $true)]
    [string[]]$ArgsRemain
)

$Root = Split-Path -Parent $MyInvocation.MyCommand.Path
Set-Location $Root

function Get-VenvPython {
    $py = Join-Path $Root ".venv\Scripts\python.exe"
    if (Test-Path $py) { return $py }
    return "python"
}

switch ($Cmd) {
    "setup" {
        if (-not (Test-Path ".venv")) {
            python -m venv .venv
        }
        & .\.venv\Scripts\Activate.ps1
        pip install -U pip
        pip install -e ".[dev,plots,rl]"
        Write-Host 'Optional DQN: pip install -e ".[torch]"'
        Write-Host "Next: .\mrf.ps1 verify-full"
    }
    "verify" {
        & (Get-VenvPython) -m mrf.console.cli --verify @ArgsRemain
    }
    "verify-full" {
        & (Get-VenvPython) -m mrf.console.cli --verify-full @ArgsRemain
    }
    "run" {
        $mrfRun = Join-Path $Root ".venv\Scripts\mrf-run.exe"
        if (Test-Path $mrfRun) {
            & $mrfRun @ArgsRemain
        } else {
            & (Get-VenvPython) -m mrf.experiment.cli @ArgsRemain
        }
    }
    "train" {
        $mrfTrain = Join-Path $Root ".venv\Scripts\mrf-train.exe"
        if (Test-Path $mrfTrain) {
            & $mrfTrain @ArgsRemain
        } else {
            & (Get-VenvPython) -m mrf.rl.cli @ArgsRemain
        }
    }
    { $_ -in @("help", "-h", "--help", "") } {
        @"
Usage: .\mrf.ps1 <cmd> [args…]

  setup         Create .venv and pip install -e `".[dev,plots,rl]`"
  verify        python -m mrf.console.cli --verify
  verify-full   python -m mrf.console.cli --verify-full
  run …         mrf-run …   (pass-through)
  train …       mrf-train … (pass-through)

Prefer console scripts after setup: mrf-run, mrf-train, multirecon.
"@
    }
    default {
        Write-Error "Unknown cmd: $Cmd (try .\mrf.ps1 help)"
        exit 2
    }
}
