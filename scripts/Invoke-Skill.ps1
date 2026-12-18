<#
.SYNOPSIS
PowerShell runner for standalone skill repository mfg-packaging-labeling-compliance.
#>
[CmdletBinding()]
param(
    [ValidateSet('Info', 'Checklist', 'Template', 'Validate', 'InstallLocal')]
    [string]$Mode = 'Info',
    [string]$Path = '',
    [string]$TargetDir = '.agents/skills/mfg-packaging-labeling-compliance'
)

$ErrorActionPreference = 'Stop'
$SkillId = '296'
$SkillSlug = 'mfg-packaging-labeling-compliance'
$RepoUrl = 'https://github.com/vbc-official/mfg-packaging-labeling-compliance.git'

$RequiredInputs = @(
    @{ Field = 'Bản thiết kế bao bì (Artwork)'; Detail = 'File thiết kế tem nhãn, hộp trong, thùng carton ngoài kèm ngôn ngữ sử dụng và vị trí dán tem.' },
    @{ Field = 'Thông tin pháp lý sản phẩm'; Detail = 'Tên hàng hóa, tên/địa chỉ tổ chức chịu trách nhiệm, xuất xứ hàng hóa, thành phần, định lượng, NSX/HSD, hướng dẫn bảo quản & cảnh báo.' },
    @{ Field = 'Yêu cầu đóng gói khách hàng/kênh bán'; Detail = 'Quy cách đóng thùng (PCS/Carton), trọng lượng tối đa thùng, loại mã vạch, tem pallet và kích thước pallet.' },
    @{ Field = 'Điều kiện vận chuyển và lưu kho'; Detail = 'Phương thức vận chuyển (đường bộ, đường biển, container lạnh), yêu cầu chống ẩm/chống sốc và tiêu chuẩn ISTA.' }
)
$Checklist = @(
    'Checklist rà soát nội dung nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP.',
    'Bảng tiêu chuẩn đóng gói (Packaging Specification) và Sơ đồ xếp pallet cho từng mã hàng.',
    'Biểu mẫu kiểm tra Dọn chuyền (Line Clearance Checklist) và Nhật ký kiểm tra in date/mã vạch.',
    'Quy trình phê duyệt thiết kế bao bì (Artwork Approval Workflow) và biên bản thử nghiệm thả rơi (Drop Test).'
)

switch ($Mode) {
    'Info' {
        [PSCustomObject]@{
            Id = $SkillId
            Slug = $SkillSlug
            Title = 'Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói'
            Category = 'Sản xuất, Chất lượng, ISO & An toàn'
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
