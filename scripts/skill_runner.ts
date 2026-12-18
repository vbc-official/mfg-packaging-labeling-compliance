import fs from "node:fs";
import path from "node:path";

export interface SkillInputSpec {
  field: string;
  detail: string;
}

export interface WorkflowStepSpec {
  stepTitle: string;
  actions: string[];
}

export interface SkillSpecification {
  id: string;
  slug: string;
  title: string;
  description: string;
  category: string;
  language: string;
  inputsRequired: SkillInputSpec[];
  workflowSteps: WorkflowStepSpec[];
  rules: string[];
  pitfalls: string[];
  checklist: string[];
}

export interface ValidationSummary {
  slug: string;
  ready: boolean;
  readinessPercent: number;
  presentFields: string[];
  missingFields: string[];
}

export const SKILL_SPEC: SkillSpecification = {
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
};

export function createInputTemplate(): Record<string, string> {
  const template: Record<string, string> = {};
  for (const item of SKILL_SPEC.inputsRequired) {
    template[item.field] = "";
  }
  return template;
}

export function validateSkillInput(payload: Record<string, unknown>): ValidationSummary {
  const presentFields: string[] = [];
  const missingFields: string[] = [];
  for (const item of SKILL_SPEC.inputsRequired) {
    const raw = payload[item.field];
    const hasValue = raw !== undefined && raw !== null && String(raw).trim().length > 0;
    if (hasValue) presentFields.push(item.field);
    else missingFields.push(item.field);
  }
  const total = SKILL_SPEC.inputsRequired.length;
  const readinessPercent = total > 0 ? Math.round((presentFields.length / total) * 1000) / 10 : 100;
  return { slug: SKILL_SPEC.slug, ready: missingFields.length === 0, readinessPercent, presentFields, missingFields };
}

function runCli(): void {
  const args = process.argv.slice(2);
  if (args.includes("--checklist")) {
    console.log(SKILL_SPEC.checklist.map((item, idx) => `${idx + 1}. [ ] ${item}`).join("\n"));
    return;
  }
  const tplIdx = args.indexOf("--template");
  if (tplIdx !== -1 && args[tplIdx + 1]) {
    const outPath = path.resolve(args[tplIdx + 1]);
    fs.writeFileSync(outPath, JSON.stringify(createInputTemplate(), null, 2) + "\n", "utf8");
    console.log("Wrote template:", outPath);
    return;
  }
  const valIdx = args.indexOf("--validate");
  if (valIdx !== -1 && args[valIdx + 1]) {
    const parsed = JSON.parse(fs.readFileSync(path.resolve(args[valIdx + 1]), "utf8")) as Record<string, unknown>;
    const result = validateSkillInput(parsed);
    console.log(JSON.stringify(result, null, 2));
    if (!result.ready) process.exitCode = 2;
    return;
  }
  console.log(JSON.stringify({
    id: SKILL_SPEC.id,
    slug: SKILL_SPEC.slug,
    title: SKILL_SPEC.title,
    category: SKILL_SPEC.category,
    inputs: SKILL_SPEC.inputsRequired.map((x) => x.field),
  }, null, 2));
}

if (process.argv[1] && process.argv[1].endsWith("skill_runner.ts")) {
  runCli();
}
