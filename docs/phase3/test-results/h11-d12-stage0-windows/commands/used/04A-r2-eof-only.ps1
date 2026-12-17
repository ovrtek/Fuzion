# Step 4A: correct EOF classification from $Stage0Rows collected by superseded Step 4.
if ($Stage0Rows.Count -ne 425) { throw "Expected 425 scanned logs. Stop." }
$EOFHeaders = @($Stage0Rows | Where-Object { $_.EOF })
$ReviewedPattern = @($Stage0Rows | Where-Object { $_.EOF -and $_.PreviousReport })
$UnexpectedEOF = @($Stage0Rows | Where-Object { $_.EOF -and -not $_.PreviousReport })
Write-Host "Logs scanned:" $Stage0Rows.Count
Write-Host "Logs ending in traceback header:" $EOFHeaders.Count
Write-Host "EOF headers immediately after report:" $ReviewedPattern.Count
Write-Host "Unexpected EOF headers:" $UnexpectedEOF.Count
Write-Host "`nBy SDK:"
$ReviewedPattern | Group-Object SDK | Select-Object Name, Count | Format-Table -AutoSize
Write-Host "`nBy phase:"
$ReviewedPattern | Group-Object Phase | Sort-Object Name | Select-Object Name, Count | Format-Table -AutoSize
