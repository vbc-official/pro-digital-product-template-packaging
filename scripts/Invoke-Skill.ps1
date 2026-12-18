<#
.SYNOPSIS
PowerShell runner for standalone skill repository pro-digital-product-template-packaging.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/pro-digital-product-template-packaging'
)

$ErrorActionPreference = 'Stop'
$SkillId = '493'
$SkillSlug = 'pro-digital-product-template-packaging'
$RepoUrl = 'https://github.com/vbc-official/pro-digital-product-template-packaging.git'

$RequiredInputs = @(
    @{ Field = 'Core Asset / System'; Detail = 'What is being packaged (Notion workspace, spreadsheet, Obsidian vault, Figma UI kit, code boilerplate).' },
    @{ Field = 'Target Buyer & Problem'; Detail = 'Who buys this and what painful manual process it replaces.' },
    @{ Field = 'Platform & Delivery Method'; Detail = 'Selling platform (Gumroad, Lemon Squeezy, Shopify) and target price range.' },
    @{ Field = 'Support Tolerance'; Detail = 'Whether offering pure self-serve or higher-ticket setup/customization tiers.' }
)
$Checklist = @(
    'Productization cleanup & sample-data polish checklist.',
    '''Start Here'' onboarding block & 3-minute Loom script.',
    'Tiered pricing & storefront landing page copy template.',
    'Pre-launch incognito QA & post-purchase email sequence.'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Packaging Templates, Notion Systems, and Digital Downloads for Sale'
            Category = 'Career, Productivity & Creator'
            RequiredInputs = $RequiredInputs.Count
            ChecklistItems = $Checklist.Count
            CloneCommand = "git clone $RepoUrl $TargetDir"
        } | Format-List
    }
    'Checklist' {
        for ($i = 0; $i -lt $Checklist.Count; $i++) {
            Write-Output ("{0}. [ ] {1}" -f ($i + 1), $Checklist[$i])
        }
    }
    'Template' {
        $outPath = if ($Path) { $Path } else { "$SkillSlug-input.json" }
        $tpl = [ordered]@{}
        foreach ($item in $RequiredInputs) { $tpl[$item.Field] = '' }
        $tpl | ConvertTo-Json -Depth 4 | Set-Content -Path $outPath -Encoding UTF8
        Write-Output "Created template at $outPath"
    }
    'Validate' {
        if (-not $Path -or -not (Test-Path $Path)) { throw "Provide an existing JSON file via -Path." }
        $payload = Get-Content -Path $Path -Raw -Encoding UTF8 | ConvertFrom-Json
        $missing = @()
        $present = @()
        foreach ($item in $RequiredInputs) {
            $f = $item.Field
            $val = $payload.$f
            if ($null -eq $val -or [string]::IsNullOrWhiteSpace([string]$val)) { $missing += $f } else { $present += $f }
        }
        [PSCustomObject]@{ Skill = $SkillSlug; Ready = ($missing.Count -eq 0); Present = $present; Missing = $missing } | ConvertTo-Json -Depth 4
        if ($missing.Count -gt 0) { exit 2 }
    }
    'InstallLocal' {
        git clone $RepoUrl $TargetDir
    }
}
