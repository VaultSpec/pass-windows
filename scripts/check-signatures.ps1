# Lists the Authenticode signature of every .exe and .msi in a folder, and fails if signing was expected but a file
# isn't signed, or its signature no longer matches the file.
#   ./scripts/check-signatures.ps1 <folder> signpath|self-signed|none
param([string]$Folder, [string]$Mode)
$bad = 0
Get-ChildItem $Folder -Recurse -Include *.exe, *.msi | ForEach-Object {
  $sig = Get-AuthenticodeSignature -FilePath $_.FullName
  Write-Host ("{0,-14} {1}  {2}" -f $sig.Status, $_.Name, $sig.SignerCertificate.Subject)
  $ok = switch ($Mode) {
    'signpath'    { $sig.Status -eq 'Valid' }
    # A self-signed certificate isn't trusted (UnknownError), but the signature must be there and match.
    'self-signed' { $sig.Status -in @('Valid', 'UnknownError') }
    default       { $true }
  }
  if (-not $ok) { $bad++ }
}
if ($bad) { Write-Error "$bad file(s) not signed as expected ($Mode)"; exit 1 }
