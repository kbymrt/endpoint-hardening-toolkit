# Read-only snapshot of selected HKLM machine policy values.
param([string]$OutputPath = "chrome-policy.json")
$ErrorActionPreference = 'Stop'
$key = 'HKLM:\SOFTWARE\Policies\Google\Chrome'
$names = @('SafeBrowsingProtectionLevel','DisableSafeBrowsingProceedAnyway','DownloadRestrictions','HttpsUpgradesEnabled')
$snapshot = [ordered]@{}
if (Test-Path $key) {
    $item = Get-Item -LiteralPath $key
    foreach ($name in $names) {
        if ($item.GetValueNames() -contains $name) {
            $snapshot[$name] = $item.GetValue($name)
        }
    }
}
$json = ConvertTo-Json -InputObject $snapshot -Depth 4
[System.IO.File]::WriteAllText([System.IO.Path]::GetFullPath($OutputPath), $json, [System.Text.UTF8Encoding]::new($false))
