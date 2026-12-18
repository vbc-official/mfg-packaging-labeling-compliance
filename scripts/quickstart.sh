#!/usr/bin/env bash
set -euo pipefail

SKILL_ID="296"
SKILL_SLUG="mfg-packaging-labeling-compliance"
REPO_URL="https://github.com/vbc-official/mfg-packaging-labeling-compliance.git"
SCRIPT_DIR="$(cd "$(dirname "${BASH_SOURCE[0]}")" && pwd)"

show_help() {
  cat <<EOF
Usage: bash scripts/quickstart.sh [--info | --inputs | --checklist | --template FILE | --validate FILE | --install DIR]
Skill: [${SKILL_ID}] ${SKILL_SLUG}
EOF
}

show_info() {
  printf 'Skill ID: %s\n' "${SKILL_ID}"
  printf 'Slug:     %s\n' "${SKILL_SLUG}"
  printf 'Repo:     %s\n' "${REPO_URL}"
}

show_inputs() {
  printf 'Required inputs for %s:\n' "${SKILL_SLUG}"
  printf '  - %s: %s\n' "Bản thiết kế bao bì (Artwork)" "File thiết kế tem nhãn, hộp trong, thùng carton ngoài kèm ngôn ngữ sử dụng và vị trí dán tem."
  printf '  - %s: %s\n' "Thông tin pháp lý sản phẩm" "Tên hàng hóa, tên/địa chỉ tổ chức chịu trách nhiệm, xuất xứ hàng hóa, thành phần, định lượng, NSX/HSD, hướng dẫn bảo quản & cảnh báo."
  printf '  - %s: %s\n' "Yêu cầu đóng gói khách hàng/kênh bán" "Quy cách đóng thùng (PCS/Carton), trọng lượng tối đa thùng, loại mã vạch, tem pallet và kích thước pallet."
  printf '  - %s: %s\n' "Điều kiện vận chuyển và lưu kho" "Phương thức vận chuyển (đường bộ, đường biển, container lạnh), yêu cầu chống ẩm/chống sốc và tiêu chuẩn ISTA."
}

show_checklist() {
  printf 'Verification checklist for %s:\n' "${SKILL_SLUG}"
  printf '%s\n' "1. [ ] Checklist rà soát nội dung nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP."
  printf '%s\n' "2. [ ] Bảng tiêu chuẩn đóng gói (Packaging Specification) và Sơ đồ xếp pallet cho từng mã hàng."
  printf '%s\n' "3. [ ] Biểu mẫu kiểm tra Dọn chuyền (Line Clearance Checklist) và Nhật ký kiểm tra in date/mã vạch."
  printf '%s\n' "4. [ ] Quy trình phê duyệt thiết kế bao bì (Artwork Approval Workflow) và biên bản thử nghiệm thả rơi (Drop Test)."
}

MODE="${1:---info}"
case "${MODE}" in
  --help|-h) show_help ;;
  --info) show_info ;;
  --inputs) show_inputs ;;
  --checklist) show_checklist ;;
  --template)
    OUT_FILE="${2:-input-template.json}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --template "${OUT_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --template "${OUT_FILE}"; fi
    ;;
  --validate)
    IN_FILE="${2:?Missing input JSON file path}"
    if command -v python >/dev/null 2>&1; then python "${SCRIPT_DIR}/run_skill.py" --validate "${IN_FILE}"; else node "${SCRIPT_DIR}/validate_skill.js" --validate "${IN_FILE}"; fi
    ;;
  --install)
    TARGET_DIR="${2:-.agents/skills/${SKILL_SLUG}}"
    git clone "${REPO_URL}" "${TARGET_DIR}"
    ;;
  *)
    show_help
    exit 1
    ;;
esac
