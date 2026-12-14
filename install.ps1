# Install or update the AG workspace on Windows.
#
#   irm https://raw.githubusercontent.com/xmusai/ag-workspace/main/install.ps1 | iex
#
# Run it in PowerShell (Start menu > "PowerShell"). Run the same command again to update.
# The workspace goes to %USERPROFILE%\AG\ag-workspace; to choose another folder:
#
#   $env:AG_DIR = "D:\Work\ag"; irm https://raw.githubusercontent.com/xmusai/ag-workspace/main/install.ps1 | iex
#
# Client and company data (07-Clients, 08-Companies, leads) is never in the repo: it stays on
# each computer, and updating never touches it. The macOS / Linux version is install.sh.

& {
    # No global 'Stop': Windows PowerShell 5.1 would treat git's progress output as an error.
    # Native commands are checked with $LASTEXITCODE instead.
    $Repo = 'https://github.com/xmusai/ag-workspace.git'
    $Dir = if ($env:AG_DIR) { $env:AG_DIR } elseif ($env:AGROCHECK_DIR) { $env:AGROCHECK_DIR } else { Join-Path $HOME 'AG\ag-workspace' }
    # Installs made before the rename to AG live in the old folder: keep updating them there.
    $OldDir = Join-Path $HOME 'AgroCheck\agrocheck-workspace'
    if (-not ($env:AG_DIR -or $env:AGROCHECK_DIR) -and -not (Test-Path $Dir) -and (Test-Path (Join-Path $OldDir '.git'))) { $Dir = $OldDir }

    function Say($m)  { Write-Host "==> $m" -ForegroundColor Green }
    function Warn($m) { Write-Host "!!  $m" -ForegroundColor Yellow }
    function Fail($m) { Write-Host "xx  $m" -ForegroundColor Red; throw $m }

    # Git stores the skill links as symlinks. Without Windows Developer Mode, git checks them out
    # as small text files, and Claude would not find the linked skills. Replace each one with a
    # directory junction (no admin rights needed) and tell git to leave it alone.
    function Repair-Links {
        $exclude = Join-Path $Dir '.git\info\exclude'
        $links = git -C $Dir ls-files -s | Where-Object { $_ -match '^120000 ' } | ForEach-Object { ($_ -split "`t", 2)[1] }
        foreach ($rel in $links) {
            $path = Join-Path $Dir $rel
            $item = Get-Item -LiteralPath $path -Force -ErrorAction SilentlyContinue
            if ($item -and ($item.Attributes -band [IO.FileAttributes]::ReparsePoint)) { continue }
            $target = (git -C $Dir cat-file -p "HEAD:$rel" | Out-String).Trim()
            $abs = [IO.Path]::GetFullPath((Join-Path (Split-Path $path -Parent) $target))
            if (-not (Test-Path -LiteralPath $abs -PathType Container)) { Warn "Link $rel points to a missing folder ($target)"; continue }
            Remove-Item -LiteralPath $path -Force -ErrorAction Stop
            New-Item -ItemType Junction -Path $path -Target $abs -ErrorAction Stop | Out-Null
            git -C $Dir update-index --skip-worktree -- $rel
            if (-not (Select-String -Path $exclude -SimpleMatch "/$rel/" -Quiet -ErrorAction SilentlyContinue)) { Add-Content -Path $exclude -Value "/$rel/" }
        }
    }

    if (-not (Get-Command git -ErrorAction SilentlyContinue)) {
        Fail 'Git is missing. Install it with:  winget install --id Git.Git -e   then open a new PowerShell window and run this again.'
    }

    if (Test-Path (Join-Path $Dir '.git')) {
        Say "Updating $Dir"
        git -C $Dir remote set-url origin $Repo
        git -C $Dir pull --rebase --autostash
        if ($LASTEXITCODE -ne 0) { Fail 'Update failed (see above). Ask Andres for help.' }
    } elseif ((Test-Path $Dir) -and (Get-ChildItem -Force $Dir | Select-Object -First 1)) {
        Fail "$Dir exists and is not a git checkout. Move it away, or set `$env:AG_DIR to another folder."
    } else {
        Say "Installing into $Dir"
        New-Item -ItemType Directory -Force -Path (Split-Path $Dir -Parent) -ErrorAction Stop | Out-Null
        git clone -c core.symlinks=true $Repo $Dir
        if ($LASTEXITCODE -ne 0) { Fail 'Download failed (see above).' }
    }
    Repair-Links

    # Local-only folders for confidential work
    New-Item -ItemType Directory -Force -Path (Join-Path $Dir '07-Clients\_internal\cases'), (Join-Path $Dir '07-Clients\_internal\reference') | Out-Null

    # Python: the index builder needs 3.8+, the credit report PDF needs reportlab.
    # "python" can be the Microsoft Store placeholder, so test each candidate for real.
    $py = $null
    $candidates = @(
        @{ Exe = 'py';      Pre = @('-3') },
        @{ Exe = 'python';  Pre = @() },
        @{ Exe = 'python3'; Pre = @() }
    )
    foreach ($c in $candidates) {
        if (-not (Get-Command $c.Exe -ErrorAction SilentlyContinue)) { continue }
        $testArgs = $c.Pre + @('-c', 'import sys; print(sys.version_info >= (3, 8))')
        $out = & $c.Exe @testArgs 2>$null
        if ($LASTEXITCODE -eq 0 -and "$out".Trim() -eq 'True') { $py = $c; break }
    }
    if ($py) {
        $pyName = (@($py.Exe) + $py.Pre) -join ' '
        $runArgs = $py.Pre + @((Join-Path $Dir '06-Operations\tools\build_indexes.py'))
        & $py.Exe @runArgs
        if ($LASTEXITCODE -ne 0) { Warn 'Index build reported a problem (see above).' }
        $checkArgs = $py.Pre + @('-c', 'import reportlab')
        & $py.Exe @checkArgs 2>$null
        if ($LASTEXITCODE -ne 0) { Warn "reportlab is missing (needed for credit report PDFs):  $pyName -m pip install --user reportlab" }
        Say "Python command on this computer: $pyName"
    } else {
        Warn 'Python 3.8+ is missing: install it with  winget install --id Python.Python.3.12 -e  (needed for indexes and PDFs).'
    }

    if (-not (Get-Command claude -ErrorAction SilentlyContinue)) {
        Warn 'Claude Code is missing. Install it with:  irm https://claude.ai/install.ps1 | iex'
    }

    if (Test-Path (Join-Path $Dir 'CLAUDE.local.md')) {
        Say "Done. Start working with:  cd `"$Dir`"; claude"
    } else {
        Say "Done. Start Claude and introduce yourself:  cd `"$Dir`"; claude `"/onboarding`""
    }
}
