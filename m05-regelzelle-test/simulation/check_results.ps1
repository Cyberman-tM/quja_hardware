[CmdletBinding()]
param()
$ErrorActionPreference = 'Stop'
$root = Join-Path $PSScriptRoot 'results'

function Read-Measures([string]$Name) {
    $values = @{}
    foreach ($line in Get-Content (Join-Path $root "$Name.log")) {
        if ($line -match '^\s*(\w+)\s*=\s*([-+0-9.eE]+)') { $values[$matches[1].ToLowerInvariant()] = [double]$matches[2] }
    }
    return $values
}
function Assert-Near([double]$Actual,[double]$Expected,[double]$Tolerance,[string]$Label) {
    if ([double]::IsNaN($Actual) -or [math]::Abs($Actual-$Expected) -gt $Tolerance) { throw "$Label`: $Actual not within $Tolerance of $Expected" }
}

$cv = Read-Measures 'case_A_cv_250mA'
$cc = Read-Measures 'case_B_cc_500mA_limit'
$reverse = Read-Measures 'case_C_reverse_source_loss'

Assert-Near $cv['vbus_40'] 4.3 0.05 'CV VBUS'
Assert-Near $cv['iload_40'] (4.3/17.2) 0.01 'CV load current'
Assert-Near (-$cv['iusb_40']) 0.25 0.02 'CV input current'
if ((5*(-$cv['iusb_40']) - $cv['vbus_40']*$cv['iload_40']) -le 0) { throw 'CV pass loss is not positive' }
Assert-Near $cv['icbus_40'] 0 0.001 'CV bus capacitor current'
Assert-Near $cc['vcs_40'] 0.5 0.02 'CC current limit'
Assert-Near $cc['iload_40'] ($cc['vbus_40']/5.733) 0.01 'CC load balance'
Assert-Near (-$cc['iusb_40']) 0.5 0.02 'CC input current'
if ((5*(-$cc['iusb_40']) - $cc['vbus_40']*$cc['iload_40']) -le 0) { throw 'CC pass loss is not positive' }
Assert-Near $cc['icbus_40'] 0 0.001 'CC bus capacitor current'
Assert-Near $reverse['iusb_80'] 0 1e-6 'reverse input current'
Assert-Near $reverse['vrevok_80'] 0 0.01 'reverse cutoff'
if ($reverse['vbus_80'] -lt 4.0) { throw "reverse external bus too low: $($reverse['vbus_80'])" }
Assert-Near (4.8*(-$reverse['iext_80'])) ($reverse['vbus_80']*$reverse['iload_80'] + 0.10*($reverse['iload_80']*$reverse['iload_80'])) 0.01 'reverse external power balance'

Write-Output 'K1/W2 plausibility checks passed: CV, CC limit, reverse cutoff'
