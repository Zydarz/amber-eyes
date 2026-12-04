R = "BaoCao_ThongKe_ChiTiet_68_Tap_VuAn.md"
s = open(R, encoding="utf-8", newline="").read()
nl = "\r\n" if "\r\n" in s else "\n"
L = s.split(nl)
for i, l in enumerate(L):
    if l.startswith("- Quota sáng 04/12: sau lượt T63/T65"):
        L[i] = ("- **Hết quota (04/12 ~08:40):** lượt `62 64` dừng ở Tập 64, ảnh 117/164 (log: *Tất cả các tài khoản Cloudflare trong pool đều đã hết hạn mức*; "
                "trước lượt này chỉ còn tài khoản 5 và 6). Tập 62 sinh đủ 148/148 (7,8 phút), Tập 64 sinh 117 ảnh (tổng 13,7 phút). "
                "**Tập 64 còn thiếu 47 ảnh** (từ `t64_a3_24_return_to_suburbs_detail` trở đi, Hồi 3 cuối → Hồi 5). Không thử lại, không chuyển Kaggle (quy tắc 25/11); "
                "chạy tiếp (bỏ qua ảnh có sẵn) bằng `py -3 .work/gen_images_cf_tap3739.py 64` khi quota reset (07:00 VN) và có lệnh người dùng (L4).")
s = nl.join(L)
s = s.replace("### XIX.1. Kết quả (đo 08:40 ngày 04/12)", "### XIX.1. Kết quả (đo 08:40 ngày 04/12; lượt sinh đã dừng vì hết quota)")
open(R, "w", encoding="utf-8", newline="").write(s)
print("ok")
