# Windows PowerShell 5.1 or later, no Python required.
param(
    [ValidateSet('zh','en')][string]$Lang = 'zh',
    [ValidateSet('choose','read','edit','preview','save','reset')][string]$Action = 'choose',
    [ValidateSet('available','unavailable','unknown')][string]$Handoff = 'unknown',
    [string]$Work, [string]$Mode, [string]$Report, [string]$Time,
    [int]$SaveAt, [int]$CompactAt, [int]$After, [int]$Minutes
)
$ErrorActionPreference = 'Stop'
$panel = Get-Content -LiteralPath (Join-Path $PSScriptRoot 'settings.json') -Raw -Encoding UTF8 | ConvertFrom-Json
$fields = 'work','mode','report','time'
$prefPath = Join-Path $HOME '.config/open-claw-continuous-work/preferences.json'

function Test-Settings {
    param($Data)
    if ($null -eq $Data) { return $false }
    $numbers = 'save_at','compact_at','after','minutes'
    if ($Data -is [hashtable]) { $names = $Data.Keys } else { $names = $Data.PSObject.Properties.Name }
    if (@($names).Count -ne 8) { return $false }
    foreach ($key in $fields) {
        $allowed = $panel.$key
        if ($key -eq 'time') { $allowed = $allowed + 'minutes' }
        if ($key -cnotin $names -or $Data.$key -isnot [string] -or
            $Data.$key -cnotin $allowed -or $Data.$key -in 'custom','check') { return $false }
    }
    foreach ($key in $numbers) {
        if ($key -cnotin $names -or ($Data.$key -isnot [int] -and $Data.$key -isnot [long]) -or
            $Data.$key -gt [int]::MaxValue) { return $false }
    }
    return ($Data.save_at -gt 0 -and $Data.save_at -lt $Data.compact_at -and
            $Data.compact_at -lt 85 -and $Data.after -gt 0 -and
            (($Data.time -eq 'hour' -and $Data.minutes -eq 60) -or
             ($Data.time -eq 'until_done' -and $Data.minutes -eq 0) -or
             ($Data.time -eq 'minutes' -and $Data.minutes -gt 0)))
}

function Read-Settings {
    try {
        $file = Get-Item -LiteralPath $prefPath -Force
        if ($file.Length -gt 4096 -or ($file.Attributes -band [IO.FileAttributes]::ReparsePoint)) { return }
        $data = Get-Content -LiteralPath $prefPath -Raw -Encoding UTF8 | ConvertFrom-Json
        if (Test-Settings $data) {
            $settings = @{}
            foreach ($item in $data.PSObject.Properties) { $settings[$item.Name] = $item.Value }
            return $settings
        }
    } catch { return }
}

function Save-Settings {
    param($Data)
    if (-not (Test-Settings $Data)) { throw 'Invalid preferences' }
    $dir = Split-Path $prefPath -Parent
    [void][IO.Directory]::CreateDirectory($dir)
    $tmp = Join-Path $dir ([IO.Path]::GetRandomFileName())
    try {
        [IO.File]::WriteAllText($tmp, (ConvertTo-Json $Data -Compress))
        if ([IO.File]::Exists($prefPath)) { [IO.File]::Replace($tmp, $prefPath, [System.Management.Automation.Language.NullString]::Value) }
        else { [IO.File]::Move($tmp, $prefPath) }
    } finally {
        if ([IO.File]::Exists($tmp)) { [IO.File]::Delete($tmp) }
    }
}

function Show-WorkSettings {
    param($Text, $Saved)
    Add-Type -AssemblyName PresentationFramework
    $markup = @'
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        WindowStartupLocation="CenterScreen" SizeToContent="WidthAndHeight"
        ResizeMode="NoResize" Background="White" FontSize="15">
  <StackPanel Width="425" Margin="24,20">
    <StackPanel.Resources>
      <Style TargetType="ComboBox">
        <Setter Property="Padding" Value="8,5"/>
        <Setter Property="Margin" Value="0,4,0,12"/>
      </Style>
    </StackPanel.Resources>
    <TextBlock Name="Question" FontSize="21" FontWeight="SemiBold"/>
    <TextBlock Name="Hint" Margin="0,8,0,14" Foreground="#475569" TextWrapping="Wrap"/>
    <TextBlock Name="Qwork"/><ComboBox Name="work"/>
    <TextBlock Name="Qmode"/><ComboBox Name="mode"/>
    <TextBlock Name="Qreport"/><ComboBox Name="report"/>
    <TextBlock Name="Qtime"/><ComboBox Name="time"/>
    <CheckBox Name="Remember" Margin="0,4,0,4" IsChecked="False"/>
    <StackPanel Orientation="Horizontal" HorizontalAlignment="Right" Margin="0,16,0,0">
      <Button Name="CancelChoice" IsCancel="True" MinWidth="90" Padding="12,5"/>
      <Button Name="ConfirmChoice" IsDefault="True" MinWidth="90" Margin="10,0,0,0" Padding="12,5"/>
    </StackPanel>
  </StackPanel>
</Window>
'@
    $window = [System.Windows.Markup.XamlReader]::Parse($markup)
    $window.Title = 'Open Claw Continuous Work'
    $window.FindName('Question').Text = $Text.title
    $window.FindName('Hint').Text = $Text.hint
    $window.FindName('Remember').Content = $Text.remember
    $window.FindName('CancelChoice').Content = $Text.cancel
    $confirm = $window.FindName('ConfirmChoice')
    $confirm.Content = $Text.start
    for ($i=0; $i -lt $fields.Count; $i++) {
        $key = $fields[$i]
        $question = $Text.questions[$i]
        if ($key -eq 'mode') { $question += " · " + $Text.capability.$Handoff }
        $window.FindName("Q$key").Text = $question
        $control = $window.FindName($key)
        $control.ItemsSource = $Text.$key
        $control.SelectedIndex = 0
        if ($Saved) {
            $value = $Saved[$key]
            $custom = $Saved.save_at -ne 60 -or $Saved.compact_at -ne 75 -or $Saved.after -ne 3
            if (($key -eq 'time' -and $value -eq 'minutes') -or
                ($key -eq 'mode' -and $custom -and $value -ne 'current')) { $value = 'custom' }
            $control.SelectedIndex = [Array]::IndexOf($panel.$key, $value)
        }
    }
    $confirm.Add_Click({ $window.DialogResult = $true })
    if ($window.ShowDialog() -ne $true) { return }
    $choice = @{ remember = ($window.FindName('Remember').IsChecked -eq $true) }
    foreach ($key in $fields) {
        $index = $window.FindName($key).SelectedIndex
        if ($index -lt 0 -or $index -ge $panel.$key.Count) { return }
        $choice[$key] = $panel.$key[$index]
    }
    return $choice
}

function Get-WorkSettings {
    if ($Action -eq 'reset') {
        if ([IO.File]::Exists($prefPath)) { [IO.File]::Delete($prefPath) }
        return @{ status='reset' }
    }
    if ($Action -eq 'save') {
        $data = @{work=$Work;mode=$Mode;report=$Report;time=$Time;save_at=$SaveAt;compact_at=$CompactAt;after=$After;minutes=$Minutes}
        if (-not (Test-Settings $data)) { return @{status='invalid'} }
        Save-Settings $data
        return @{status='saved'}
    }
    if ($Action -in 'read','choose') {
        $data = Read-Settings
        if ($data) { return $data + @{status='selected';source='saved'} }
        if ($Action -eq 'read') { return @{status='unset'} }
    }
    if ($env:OS -ne 'Windows_NT' -or -not [Environment]::UserInteractive) {
        return @{status='unavailable'}
    }
    $saved = if ($Action -eq 'edit') { Read-Settings }
    $data = Show-WorkSettings $panel.$Lang $saved
    if ($null -eq $data) { return @{status='cancelled'} }
    $remember = $data.remember
    $data.Remove('remember')
    $data.save_at = 60
    $data.compact_at = 75
    $data.after = 3
    $data.minutes = if ($data.time -eq 'hour') { 60 } else { 0 }
    if ($Action -eq 'preview') { return $data + @{status='preview'} }
    if ($data.mode -eq 'check') {
        return $data + @{status='check_requested';handoff=$Handoff;remember=$remember}
    }
    if ($data.mode -eq 'custom' -or $data.time -eq 'custom') {
        return $data + @{status='needs_input';remember=$remember}
    }
    if (-not (Test-Settings $data)) { return @{status='invalid'} }
    $outcome = $data + @{status='selected';source='dialog'}
    if ($remember) {
        try { Save-Settings $data; $outcome.saved = $true }
        catch { $outcome.saved = $false }
    }
    return $outcome
}

try { $result = Get-WorkSettings }
catch { $result = @{status='unavailable'} }
ConvertTo-Json -InputObject $result -Compress
