# setup_task.ps1 - register the hourly paper-book refresh task (Windows Task Scheduler)
# Runs at :05 every hour (1h bars close at :00), catches up after sleep, battery-friendly.

$dir  = "C:\Users\Lenovo\Downloads\QUANT-LAB-BOT-CLAUDE\quant_lab\quant_lab"
$name = "QuantLab_PaperHourly"

# next :05 from now
$at = (Get-Date).Date.AddMinutes(5)
while ($at -lt (Get-Date)) { $at = $at.AddHours(1) }

$action  = New-ScheduledTaskAction -Execute "wscript.exe" -Argument "`"$dir\run_paper_books.vbs`""
$trigger = New-ScheduledTaskTrigger -Once -At $at `
            -RepetitionInterval (New-TimeSpan -Hours 1) `
            -RepetitionDuration (New-TimeSpan -Days 3650)
$settings = New-ScheduledTaskSettingsSet -StartWhenAvailable `
             -AllowStartIfOnBatteries -DontStopIfGoingOnBatteries `
             -ExecutionTimeLimit (New-TimeSpan -Minutes 15)

Register-ScheduledTask -TaskName $name -Action $action -Trigger $trigger -Settings $settings -Force | Out-Null
$t = Get-ScheduledTask -TaskName $name
$i = Get-ScheduledTaskInfo -TaskName $name
Write-Output ("registered: " + $t.TaskName + " | state: " + $t.State + " | next run: " + $i.NextRunTime)
