# Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói

> **Nhóm chuyên môn:** Sản xuất, Chất lượng, ISO & An toàn | **Kho độc lập:** `vbc-official/mfg-packaging-labeling-compliance` | **Giấy phép:** MIT

Xây dựng checklist kiểm soát tuân thủ quy định ghi nhãn hàng hóa (Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP), kiểm tra chất lượng in mã vạch (GS1/EAN/UPC), thông tin cảnh báo và quy cách đóng gói vận chuyển tránh rủi ro bị trả hàng hoặc phạt hành chính.

---

## 1. Chức năng cốt lõi của Skill

Skill này giúp AI Agent và người dùng thực hiện trọn vẹn nghiệp vụ **Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói** theo quy trình chuẩn hóa:
1. **Kiểm tra & thu thập đủ đầu vào bắt buộc:** Tự động rà soát 4 trường dữ liệu đầu vào trước khi xử lý.
2. **Thực thi theo quy trình 5 bước chuẩn:** Dẫn dắt từng bước từ phân tích điều kiện, áp dụng căn cứ pháp lý đến hoàn thiện hồ sơ/kết quả đầu ra.
3. **Kiểm soát rủi ro & nghiệm thu:** Áp dụng các quy tắc kiểm soát bắt buộc, cảnh báo lỗi thường gặp và xuất checklist nghiệm thu 4 điểm.

## 2. Khi nào kích hoạt & Câu lệnh gọi mẫu

- Doanh nghiệp chuẩn bị tung sản phẩm mới ra thị trường nội địa hoặc xuất khẩu, cần kiểm tra nội dung bắt buộc trên tem nhãn bao bì trước khi in hàng loạt.
- Thường xuyên xảy ra lỗi in sai hạn sử dụng, sai mã vạch không quét được tại siêu thị/kho đối tác, hoặc hàng bị móp méo khi vận chuyển.
- Cần chuẩn hóa quy trình kiểm tra bao bì và nhãn mác đầu vào (Artwork Proofing) và tại công đoạn đóng gói cuối chuyền.

**Ví dụ câu lệnh gọi AI Agent (Prompt mẫu):**
- *"Áp dụng skill `mfg-packaging-labeling-compliance` để thực hiện: Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói."*
- *"Kiểm tra dữ liệu đầu vào và lập checklist nghiệm thu cho nghiệp vụ Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói."*
- *"Hướng dẫn chi tiết từng bước và cảnh báo lỗi thường gặp khi làm Kiểm tra quy chuẩn ghi nhãn hàng hóa, mã vạch và quy cách đóng gói."*

## 3. Căn cứ pháp lý & Chuẩn nghiệp vụ

- Nghị định 43/2017/NĐ-CP và Nghị định 111/2021/NĐ-CP sửa đổi, bổ sung một số điều của Nghị định về Nhãn hàng hóa tại Việt Nam.
- Tiêu chuẩn mã số mã vạch quốc tế GS1 (EAN-13, ITF-14, GS1-128) và quy chuẩn độ tương phản/độ nét mã vạch ISO/IEC 15416.
- Tiêu chuẩn kiểm tra độ bền đóng gói vận chuyển ISTA (International Safe Transit Association) và quy định ghi nhãn xuất khẩu của thị trường đích (FDA/EU/CE nếu xuất khẩu).

## 4. Dữ liệu đầu vào cần chuẩn bị

| Trường dữ liệu | Mô tả & Yêu cầu cụ thể |
| :--- | :--- |
| **Bản thiết kế bao bì (Artwork)** | File thiết kế tem nhãn, hộp trong, thùng carton ngoài kèm ngôn ngữ sử dụng và vị trí dán tem. |
| **Thông tin pháp lý sản phẩm** | Tên hàng hóa, tên/địa chỉ tổ chức chịu trách nhiệm, xuất xứ hàng hóa, thành phần, định lượng, NSX/HSD, hướng dẫn bảo quản & cảnh báo. |
| **Yêu cầu đóng gói khách hàng/kênh bán** | Quy cách đóng thùng (PCS/Carton), trọng lượng tối đa thùng, loại mã vạch, tem pallet và kích thước pallet. |
| **Điều kiện vận chuyển và lưu kho** | Phương thức vận chuyển (đường bộ, đường biển, container lạnh), yêu cầu chống ẩm/chống sốc và tiêu chuẩn ISTA. |

**Mẫu JSON đầu vào (`input.json`):**
```json
{
  "Bản thiết kế bao bì (Artwork)": "<File thiết kế tem nhãn, hộp trong, thùng carton >",
  "Thông tin pháp lý sản phẩm": "<Tên hàng hóa, tên/địa chỉ tổ chức chịu trách nhi>",
  "Yêu cầu đóng gói khách hàng/kênh bán": "<Quy cách đóng thùng (PCS/Carton), trọng lượng tố>",
  "Điều kiện vận chuyển và lưu kho": "<Phương thức vận chuyển (đường bộ, đường biển, co>"
}
```

## 5. Quy trình thực hiện chi tiết từng bước

### Bước 1: Kiểm tra nội dung bắt buộc trên nhãn hàng hóa (Label Compliance Check)
  - Đối chiếu bản thiết kế (Artwork) với Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP: kiểm tra đủ nội dung bắt buộc chung (Tên hàng, Tên & địa chỉ đơn vị chịu trách nhiệm, Xuất xứ) và nội dung bắt buộc theo tính chất từng nhóm hàng (Thành phần, Định lượng, NSX/HSD, Cảnh báo an toàn).
  - Với hàng nhập khẩu bán tại Việt Nam, kiểm tra sự đầy đủ và chính xác của Nhãn phụ tiếng Việt; với hàng xuất khẩu, kiểm tra quy định nước nhập khẩu (ví dụ: Made in Vietnam).

### Bước 2: Kiểm tra thiết kế và chất lượng quét mã vạch (Barcode Verification)
  - Kiểm tra đúng chuẩn mã vạch (EAN-13/UPC-A cho đơn vị bán lẻ, ITF-14/GS1-128 cho thùng carton) và đối chiếu đúng dãy số đã đăng ký.
  - Kiểm tra khoảng trống yên tĩnh (Quiet Zone) hai bên mã vạch, độ tương phản màu (tránh in mã vạch màu đỏ trên nền trắng hoặc nền tối), và quét thử thực tế trên bản in mẫu.

### Bước 3: Kiểm tra quy cách đóng gói và thử nghiệm bảo vệ sản phẩm
  - Xây dựng Thông số đóng gói (Packaging Specification): kích thước thùng, định lượng sóng carton (3-5-7 lớp), vật liệu chèn lót chống sốc/ẩm và sơ đồ xếp pallet.
  - Thực hiện thử nghiệm thả rơi (Drop Test) và thử nghiệm xếp chồng chịu nén (Compression Test) đối với sản phẩm dễ vỡ hoặc đơn hàng xuất khẩu đường biển.

### Bước 4: Thiết lập kiểm soát chống nhầm lẫn nhãn trên chuyền đóng gói (Line Clearance)
  - Áp dụng quy trình Dọn chuyền (Line Clearance) bắt buộc trước khi đổi mã hàng: thu hồi 100% tem nhãn, bao bì, thùng carton của mã hàng cũ ra khỏi khu vực đóng gói.
  - Kiểm tra mẫu in date (NSX/HSD/Lot) và quét thử mã vạch đầu mỗi ca và sau mỗi lần thay cuộn ruy-băng/tem.

### Bước 5: Lưu mẫu đối chứng và phê duyệt phát hành in ấn
  - Áp dụng quy trình ký duyệt Artwork đa bộ phận (Pháp chế/QA - Kinh doanh - Thiết kế) trước khi gửi nhà in; kiểm tra bản in thử (Press Proof).
  - Lưu giữ mẫu bao bì đã duyệt tại kho và bộ phận OQC để đối chiếu khi nhập kho bao bì mới.

## 6. Công thức, Định mức & Quy tắc kiểm soát

- Nguyên tắc màu mã vạch: Thanh vạch phải tối màu (đen, xanh đậm) trên nền sáng (trắng, vàng nhạt); tuyệt đối không in vạch màu đỏ/cam vì máy quét laser đỏ không đọc được.
- Quy tắc Line Clearance: Không được tồn tại đồng thời 2 loại tem nhãn của 2 mã hàng khác nhau trên cùng một bàn đóng gói.
- Độ chính xác ghi nhãn: Chiều cao chữ và số của nội dung bắt buộc phải rõ ràng, tương phản với nền và tuân thủ đơn vị đo lường hợp pháp (g, kg, ml, l, cm).

## 7. Lỗi thường gặp & Checklist nghiệm thu

### Lỗi thực tế cần tránh
- [!] In hàng trăm nghìn vỏ hộp xong mới phát hiện sai lỗi chính tả, thiếu dòng xuất xứ hàng hóa hoặc mã vạch bị cắt mất khoảng trắng hai bên nên máy quét không đọc được.
- [!] Quên dọn sạch tem nhãn cũ khi chuyển mã hàng trên chuyền, dẫn đến dán nhầm nhãn sản phẩm A lên sản phẩm B.
- [!] Thùng carton xuất khẩu đi đường biển bị ẩm mềm và sập pallet do chọn loại giấy carton không chịu ẩm hoặc xếp thùng vượt mép pallet.

### Checklist đầu ra bắt buộc
- [ ] Checklist rà soát nội dung nhãn hàng hóa theo Nghị định 43/2017/NĐ-CP và 111/2021/NĐ-CP.
- [ ] Bảng tiêu chuẩn đóng gói (Packaging Specification) và Sơ đồ xếp pallet cho từng mã hàng.
- [ ] Biểu mẫu kiểm tra Dọn chuyền (Line Clearance Checklist) và Nhật ký kiểm tra in date/mã vạch.
- [ ] Quy trình phê duyệt thiết kế bao bì (Artwork Approval Workflow) và biên bản thử nghiệm thả rơi (Drop Test).

## 8. Hướng dẫn Cài đặt & Cấu trúc Kho

### Cài đặt trực tiếp vào dự án / công cụ AI
```bash
git clone https://github.com/vbc-official/mfg-packaging-labeling-compliance.git
```

- **Antigravity Plugin:** chép thư mục này vào `%USERPROFILE%\.gemini\config\plugins\mfg-packaging-labeling-compliance` (Windows) hoặc `~/.gemini/config/plugins/mfg-packaging-labeling-compliance` (macOS/Linux).
- **Standalone Skill (Antigravity / Claude Code / Codex / Cursor / Gemini CLI):** chép `skills/mfg-packaging-labeling-compliance/` vào `.agents/skills/mfg-packaging-labeling-compliance` hoặc `.claude/skills/mfg-packaging-labeling-compliance`.

### Cấu trúc tệp trong Repository
```text
mfg-packaging-labeling-compliance/
├── SKILL.md                              # Hướng dẫn chuẩn cho AI Agent (YAML + 6 mục)
├── skills/mfg-packaging-labeling-compliance/SKILL.md         # Bản tương thích Plugin/Agents
├── plugin.json                           # Metadata Antigravity Plugin
├── README.md                             # Tài liệu hướng dẫn đầy đủ
└── assets/icon.svg
```

## Giấy phép

MIT License - Copyright (c) 2026 Vietnam Enterprise Community Development Co., Ltd. (VBC).
