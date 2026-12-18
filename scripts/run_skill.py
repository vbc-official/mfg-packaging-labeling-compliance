#!/usr/bin/env python3
"""Python runner and input validator for mfg-packaging-labeling-compliance."""

import argparse
import json
import sys
from pathlib import Path
from typing import Any, Dict, List

SKILL_SPEC: Dict[str, Any] = json.loads(r"""{
  "id": "296",
  "slug": "mfg-packaging-labeling-compliance",
  "title": "Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói",
  "description": "Xây dựng checklist kiểm soát tuân thủ quy định ghi nhãn hàng hóa (Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP), kiểm tra chất lượng in mã vạch (GS1/EAN/UPC), thông tin cảnh báo và quy cách đóng gói vận chuyển tránh rủi ro bị trả hàng hoặc phạt hành chính.",
  "category": "Sản xuất, Chất lượng, ISO & An toàn",
  "language": "vi",
  "nd30Compliant": false,
  "inputsRequired": [
    {
      "field": "Bản thiết kế bao bì (Artwork)",
      "detail": "File thiết kế tem nhãn, hộp trong, thùng carton ngoài kèm ngôn ngữ sử dụng và vị trí dán tem."
    },
    {
      "field": "Thông tin pháp lý sản phẩm",
      "detail": "Tên hàng hóa, tên/địa chỉ tổ chức chịu trách nhiệm, xuất xứ hàng hóa, thành phần, định lượng, NSX/HSD, hướng dẫn bảo quản & cảnh báo."
    },
    {
      "field": "Yêu cầu đóng gói khách hàng/kênh bán",
      "detail": "Quy cách đóng thùng (PCS/Carton), trọng lượng tối đa thùng, loại mã vạch, tem pallet và kích thước pallet."
    },
    {
      "field": "Điều kiện vận chuyển và lưu kho",
      "detail": "Phương thức vận chuyển (đường bộ, đường biển, container lạnh), yêu cầu chống ẩm/chống sốc và tiêu chuẩn ISTA."
    }
  ],
  "workflowSteps": [
    {
      "stepTitle": "Kiểm tra nội dung bắt buộc trên nhãn hàng hóa (Label Compliance Check)",
      "actions": [
        "Đối chiếu bản thiết kế (Artwork) với Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP: kiểm tra đủ nội dung bắt buộc chung (Tên hàng, Tên & địa chỉ đơn vị chịu trách nhiệm, Xuất xứ) và nội dung bắt buộc theo tính chất từng nhóm hàng (Thành phần, Định lượng, NSX/HSD, Cảnh báo an toàn).",
        "Với hàng nhập khẩu bán tại Việt Nam, kiểm tra sự đầy đủ và chính xác của Nhãn phụ tiếng Việt; với hàng xuất khẩu, kiểm tra quy định nước nhập khẩu (ví dụ: Made in Vietnam)."
      ]
    },
    {
      "stepTitle": "Kiểm tra thiết kế và chất lượng quét mã vạch (Barcode Verification)",
      "actions": [
        "Kiểm tra đúng chuẩn mã vạch (EAN-13/UPC-A cho đơn vị bán lẻ, ITF-14/GS1-128 cho thùng carton) và đối chiếu đúng dãy số đã đăng ký.",
        "Kiểm tra khoảng trống yên tĩnh (Quiet Zone) hai bên mã vạch, độ tương phản màu (tránh in mã vạch màu đỏ trên nền trắng hoặc nền tối), và quét thử thực tế trên bản in mẫu."
      ]
    },
    {
      "stepTitle": "Kiểm tra quy cách đóng gói và thử nghiệm bảo vệ sản phẩm",
      "actions": [
        "Xây dựng Thông số đóng gói (Packaging Specification): kích thước thùng, định lượng sóng carton (3-5-7 lớp), vật liệu chèn lót chống sốc/ẩm và sơ đồ xếp pallet.",
        "Thực hiện thử nghiệm thả rơi (Drop Test) và thử nghiệm xếp chồng chịu nén (Compression Test) đối với sản phẩm dễ vỡ hoặc đơn hàng xuất khẩu đường biển."
      ]
    },
    {
      "stepTitle": "Thiết lập kiểm soát chống nhầm lẫn nhãn trên chuyền đóng gói (Line Clearance)",
      "actions": [
        "Áp dụng quy trình Dọn chuyền (Line Clearance) bắt buộc trước khi đổi mã hàng: thu hồi 100% tem nhãn, bao bì, thùng carton của mã hàng cũ ra khỏi khu vực đóng gói.",
        "Kiểm tra mẫu in date (NSX/HSD/Lot) và quét thử mã vạch đầu mỗi ca và sau mỗi lần thay cuộn ruy-băng/tem."
      ]
    },
    {
      "stepTitle": "Lưu mẫu đối chứng và phê duyệt phát hành in ấn",
      "actions": [
        "Áp dụng quy trình ký duyệt Artwork đa bộ phận (Pháp chế/QA - Kinh doanh - Thiết kế) trước khi gửi nhà in; kiểm tra bản in thử (Press Proof).",
        "Lưu giữ mẫu bao bì đã duyệt tại kho và bộ phận OQC để đối chiếu khi nhập kho bao bì mới."
      ]
    }
  ],
  "rules": [
    "Nguyên tắc màu mã vạch: Thanh vạch phải tối màu (đen, xanh đậm) trên nền sáng (trắng, vàng nhạt); tuyệt đối không in vạch màu đỏ/cam vì máy quét laser đỏ không đọc được.",
    "Quy tắc Line Clearance: Không được tồn tại đồng thời 2 loại tem nhãn của 2 mã hàng khác nhau trên cùng một bàn đóng gói.",
    "Độ chính xác ghi nhãn: Chiều cao chữ và số của nội dung bắt buộc phải rõ ràng, tương phản với nền và tuân thủ đơn vị đo lường hợp pháp (g, kg, ml, l, cm)."
  ],
  "pitfalls": [
    "In hàng trăm nghìn vỏ hộp xong mới phát hiện sai lỗi chính tả, thiếu dòng xuất xứ hàng hóa hoặc mã vạch bị cắt mất khoảng trắng hai bên nên máy quét không đọc được.",
    "Quên dọn sạch tem nhãn cũ khi chuyển mã hàng trên chuyền, dẫn đến dán nhầm nhãn sản phẩm A lên sản phẩm B.",
    "Thùng carton xuất khẩu đi đường biển bị ẩm mềm và sập pallet do chọn loại giấy carton không chịu ẩm hoặc xếp thùng vượt mép pallet."
  ],
  "checklist": [
    "Checklist rà soát nội dung nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP.",
    "Bảng tiêu chuẩn đóng gói (Packaging Specification) và Sơ đồ xếp pallet cho từng mã hàng.",
    "Biểu mẫu kiểm tra Dọn chuyền (Line Clearance Checklist) và Nhật ký kiểm tra in date/mã vạch.",
    "Quy trình phê duyệt thiết kế bao bì (Artwork Approval Workflow) và biên bản thử nghiệm thả rơi (Drop Test)."
  ]
}""")


def build_template() -> Dict[str, str]:
    """Create starter JSON keyed by every required field."""
    return {item["field"]: "" for item in SKILL_SPEC["inputsRequired"]}


def validate_payload(payload: Dict[str, Any]) -> Dict[str, Any]:
    """Validate input JSON against required fields."""
    missing: List[str] = []
    present: List[str] = []
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        val = payload.get(field)
        if val is None or (isinstance(val, str) and not val.strip()):
            missing.append(field)
        else:
            present.append(field)
    total = len(SKILL_SPEC["inputsRequired"])
    score = round((len(present) / total) * 100, 1) if total else 100.0
    return {
        "skill": SKILL_SPEC["slug"],
        "ready": len(missing) == 0,
        "readinessPercent": score,
        "presentFields": present,
        "missingFields": missing,
    }


def render_runbook(payload: Dict[str, Any]) -> str:
    """Render structured Markdown runbook from supplied inputs."""
    lines = [
        f"# Runbook: [{SKILL_SPEC['id']}] {SKILL_SPEC['title']}",
        f"- Category: {SKILL_SPEC['category']}",
        "",
        "## Provided Inputs",
    ]
    for item in SKILL_SPEC["inputsRequired"]:
        field = item["field"]
        lines.append(f"- **{field}**: {payload.get(field, '<missing>')}")
    lines.append("")
    lines.append("## Workflow Steps")
    for idx, step in enumerate(SKILL_SPEC["workflowSteps"], start=1):
        lines.append(f"{idx}. **{step['stepTitle']}**")
        for act in step["actions"]:
            lines.append(f"   - {act}")
    lines.append("")
    lines.append("## Checklist")
    for chk in SKILL_SPEC["checklist"]:
        lines.append(f"- [ ] {chk}")
    return "\n".join(lines)


def export_markdown_report(payload: Dict[str, Any], out_path: Path) -> None:
    """Write a complete Markdown audit and checklist report to disk."""
    validation = validate_payload(payload)
    sections = [
        render_runbook(payload),
        "",
        "## Readiness Assessment",
        f"- Ready: {validation['ready']}",
        f"- Readiness Score: {validation['readinessPercent']}%",
        f"- Missing Fields: {', '.join(validation['missingFields']) or 'None'}",
        "",
        "## Key Rules & Guardrails",
    ]
    for rule in SKILL_SPEC["rules"]:
        sections.append(f"- {rule}")
    sections.append("")
    sections.append("## Common Pitfalls")
    for pitfall in SKILL_SPEC["pitfalls"]:
        sections.append(f"- {pitfall}")
    out_path.write_text("\n".join(sections) + "\n", encoding="utf-8")


def main() -> int:
    parser = argparse.ArgumentParser(description=f"Runner for {SKILL_SPEC['slug']}")
    parser.add_argument("--info", action="store_true")
    parser.add_argument("--checklist", action="store_true")
    parser.add_argument("--template", metavar="FILE")
    parser.add_argument("--validate", metavar="FILE")
    parser.add_argument("--runbook", metavar="FILE")
    args = parser.parse_args()

    if args.template:
        out_path = Path(args.template)
        out_path.write_text(json.dumps(build_template(), indent=2, ensure_ascii=False) + "\n", encoding="utf-8")
        print(f"Wrote starter input template to {out_path}")
        return 0
    if args.validate:
        data = json.loads(Path(args.validate).read_text(encoding="utf-8"))
        report = validate_payload(data)
        print(json.dumps(report, indent=2, ensure_ascii=False))
        return 0 if report["ready"] else 2
    if args.runbook:
        data = json.loads(Path(args.runbook).read_text(encoding="utf-8"))
        print(render_runbook(data))
        return 0
    if args.checklist:
        for idx, chk in enumerate(SKILL_SPEC["checklist"], start=1):
            print(f"{idx}. [ ] {chk}")
        return 0

    print(json.dumps({
        "id": SKILL_SPEC["id"],
        "slug": SKILL_SPEC["slug"],
        "title": SKILL_SPEC["title"],
        "category": SKILL_SPEC["category"],
        "requiredInputCount": len(SKILL_SPEC["inputsRequired"]),
        "workflowStepCount": len(SKILL_SPEC["workflowSteps"]),
    }, indent=2, ensure_ascii=False))
    return 0


if __name__ == "__main__":
    sys.exit(main())
