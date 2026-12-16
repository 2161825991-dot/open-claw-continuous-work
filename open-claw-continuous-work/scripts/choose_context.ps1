# Windows PowerShell 5.1. Save as UTF-8 with BOM so Chinese labels display correctly.
param([ValidateSet('zh', 'en')][string]$Lang = 'zh')

$ErrorActionPreference = 'Stop'

function Get-ChoiceResult {
    param([string]$Choice)
    switch ($Choice) {
        'manual' { return @{ status = 'selected'; mode = 'manual' } }
        'auto' { return @{ status = 'selected'; mode = 'auto' } }
        'current' { return @{ status = 'selected'; mode = 'current' } }
        'custom' { return @{ status = 'needs_input' } }
        default { return @{ status = 'cancelled' } }
    }
}

function Show-ContextChoice {
    param([string]$Language)
    Add-Type -AssemblyName PresentationFramework
    $markup = @'
<Window xmlns="http://schemas.microsoft.com/winfx/2006/xaml/presentation"
        WindowStartupLocation="CenterScreen" SizeToContent="WidthAndHeight"
        ResizeMode="NoResize" Background="White" FontSize="15">
  <StackPanel Width="440" Margin="24,20">
    <TextBlock Name="Question" FontSize="21" FontWeight="SemiBold" TextWrapping="Wrap"/>
    <TextBlock Name="Hint" Margin="0,8,0,14" Foreground="#475569" TextWrapping="Wrap"/>
    <StackPanel Name="Options">
      <StackPanel.Resources>
        <Style TargetType="RadioButton">
          <Setter Property="Margin" Value="0,8"/>
          <Setter Property="VerticalContentAlignment" Value="Center"/>
        </Style>
      </StackPanel.Resources>
      <RadioButton Name="ManualOption" Tag="manual"/>
      <RadioButton Name="AutoOption" Tag="auto"/>
      <RadioButton Name="CurrentOption" Tag="current"/>
      <RadioButton Name="CustomOption" Tag="custom"/>
    </StackPanel>
    <StackPanel Orientation="Horizontal" HorizontalAlignment="Right" Margin="0,16,0,0">
      <Button Name="CancelChoice" IsCancel="True" MinWidth="90" Padding="12,5"/>
      <Button Name="ConfirmChoice" IsEnabled="False" IsDefault="True"
              MinWidth="90" Margin="10,0,0,0" Padding="12,5"/>
    </StackPanel>
  </StackPanel>
</Window>
'@
    $window = [System.Windows.Markup.XamlReader]::Parse($markup)
    $window.Title = 'Open Claw Continuous Work'
    $confirm = $window.FindName('ConfirmChoice')
    if ($Language -eq 'zh') {
        $window.FindName('Question').Text = '对话太长时，怎么办？'
        $window.FindName('Hint').Text = '选前两项，助手会先记下进度。换对话时只带上继续工作需要的信息。'
        $window.FindName('ManualOption').Content = '先给我一份进度说明，我自己开新对话（推荐）'
        $window.FindName('AutoOption').Content = '让助手开新对话，带上进度接着做'
        $window.FindName('CurrentOption').Content = '只在这里做，不换对话'
        $window.FindName('CustomOption').Content = '我自己设置，回到聊天里填'
        $window.FindName('CancelChoice').Content = '取消'
        $confirm.Content = '确认选择'
    } else {
        $window.FindName('Question').Text = 'What if this chat gets too long?'
        $window.FindName('Hint').Text = 'The first two options save your progress. Only the details needed to continue go into the next chat.'
        $window.FindName('ManualOption').Content = 'Give me a summary. I will start a new chat.'
        $window.FindName('AutoOption').Content = 'Start a new chat with the summary and keep going.'
        $window.FindName('CurrentOption').Content = 'Stay in this chat.'
        $window.FindName('CustomOption').Content = 'Let me choose the details in chat.'
        $window.FindName('CancelChoice').Content = 'Cancel'
        $confirm.Content = 'Confirm'
    }
    $options = $window.FindName('Options').Children
    foreach ($option in $options) {
        $option.Add_Checked({ $confirm.IsEnabled = $true })
    }
    $confirm.Add_Click({ $window.DialogResult = $true })
    if ($window.ShowDialog() -eq $true) {
        foreach ($option in $options) {
            if ($option.IsChecked -eq $true) { return $option.Tag }
        }
    }
}

try {
    if ($env:OS -ne 'Windows_NT' -or -not [Environment]::UserInteractive) {
        $result = @{ status = 'unavailable' }
    } else {
        $choice = Show-ContextChoice -Language $Lang
        $result = Get-ChoiceResult -Choice $choice
    }
} catch {
    $result = @{ status = 'unavailable' }
}
ConvertTo-Json -InputObject $result -Compress
