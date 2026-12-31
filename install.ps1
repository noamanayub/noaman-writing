# Copies every skill, agent and guide in this folder into Claude Code, Gemini/Antigravity, Cursor, or Codex.
# Run it again after you change a file here:
#   powershell -ExecutionPolicy Bypass -File .\install.ps1
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target gemini
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target all
#   powershell -ExecutionPolicy Bypass -File .\install.ps1 -Target claude -SkipGlobalRules
# It replaces only skill folders it installed itself, plus the noaman agents. Any other skill with the same name is left alone.
# So make your changes here, not in the installed copy.
param(
    [ValidateSet('claude', 'gemini', 'cursor', 'codex', 'all')]
    [string]$Target = 'claude',
    [switch]$SkipGlobalRules
)

$ErrorActionPreference = 'Stop'
$mark = '.installed-by-noaman'

$targetsToRun = if ($Target -eq 'all') { @('claude', 'gemini', 'cursor', 'codex') } else { @($Target) }

foreach ($t in $targetsToRun) {
    $skills = $null
    $agents = $null
    $rules  = $null

    switch ($t) {
        'claude' {
            $base   = if ($env:CLAUDE_CONFIG_DIR) { $env:CLAUDE_CONFIG_DIR } else { Join-Path $env:USERPROFILE '.claude' }
            $skills = Join-Path $base 'skills'
            $agents = Join-Path $base 'agents'
            $rules  = Join-Path $base 'rules'
        }
        'gemini' {
            $skills = Join-Path $env:USERPROFILE '.gemini\config\skills'
        }
        'cursor' {
            $skills = Join-Path $env:USERPROFILE '.cursor\skills'
        }
        'codex' {
            $base   = if ($env:CODEX_HOME) { $env:CODEX_HOME } else { Join-Path $env:USERPROFILE '.codex' }
            $skills = Join-Path $base 'skills'
        }
    }

    New-Item -ItemType Directory -Force $skills | Out-Null
    if ($agents) { New-Item -ItemType Directory -Force $agents | Out-Null }
    if ($rules -and -not $SkipGlobalRules) { New-Item -ItemType Directory -Force $rules | Out-Null }

    $done = @(); $skipped = @()

    foreach ($file in Get-ChildItem -LiteralPath $PSScriptRoot -Recurse -Filter SKILL.md) {
        $from = $file.Directory
        $to = Join-Path $skills $from.Name
        if (Test-Path -LiteralPath $to) {
            if (-not (Test-Path -LiteralPath (Join-Path $to $mark))) { $skipped += $from.Name; continue }
            Remove-Item -LiteralPath $to -Recurse -Force
        }
        Copy-Item -LiteralPath $from.FullName -Destination $to -Recurse
        New-Item -ItemType File -Path (Join-Path $to $mark) | Out-Null
        $done += $from.Name
    }

    # Copy top-level folder guides and agent prompts inside noaman-research-writing only if this installer owns it.
    $agentSrc = Join-Path $PSScriptRoot '7 Multi Agents\agents'
    if ($done -contains 'noaman-research-writing') {
        $shared = Join-Path $skills 'noaman-research-writing\references'
        New-Item -ItemType Directory -Force $shared | Out-Null
        Get-ChildItem -LiteralPath $PSScriptRoot -Directory | ForEach-Object {
            Get-ChildItem -LiteralPath $_.FullName -Filter *.md -File
        } | Copy-Item -Destination $shared -Force

        $sharedAgents = Join-Path $skills 'noaman-research-writing\agents'
        New-Item -ItemType Directory -Force $sharedAgents | Out-Null
        if (Test-Path -LiteralPath $agentSrc) {
            Get-ChildItem -LiteralPath $agentSrc -Filter noaman-*.md | Copy-Item -Destination $sharedAgents -Force
        }
    }

    if ($agents -and (Test-Path -LiteralPath $agentSrc)) {
        Get-ChildItem -LiteralPath $agentSrc -Filter noaman-*.md | Copy-Item -Destination $agents -Force
    }

    # Copy all sr-screener agents when present.
    $srAgents = Join-Path $PSScriptRoot '4 Review\sr-screener\agents'
    if ($agents -and (Test-Path -LiteralPath $srAgents)) {
        Get-ChildItem -LiteralPath $srAgents -Filter *.md | Copy-Item -Destination $agents -Force
    }

    if ($rules -and -not $SkipGlobalRules) {
        $wikiRule = Join-Path $PSScriptRoot '6 AI & Plag\WIKIPEDIA-AI-RULES.md'
        if (Test-Path -LiteralPath $wikiRule) {
            Copy-Item -LiteralPath $wikiRule -Destination $rules -Force
        }
    }

    Write-Host "[$t] Installed $($done.Count) skills in ${skills}:"
    $done | Sort-Object | ForEach-Object { Write-Host "  /$_" }
    if ($skipped) { Write-Host "[$t] Left alone (not installed by this script): $($skipped -join ', ')" }
}

Write-Host 'Done. Open a new chat in your agent and start with /noaman-research-writing (or ask to use noaman-research-writing).'
