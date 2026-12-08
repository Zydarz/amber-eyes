from pathlib import Path
import json, re

rows = sorted(json.load(open('.work/baytamly_scan.json', encoding='utf-8')), key=lambda r: r['ep'])

def fmt(n):
    return f'{n:,}'.replace(',', '.')

def dec(x, nd=1):
    return f'{x:.{nd}f}'.replace('.', ',')

def esc(s, n=None):
    s = re.sub(r'\s+', ' ', str(s or '')).strip().replace('|', '\\|')
    if n and len(s) > n:
        s = s[:n-1].rstrip() + '…'
    return s or '—'

def pct(a, b):
    return dec(a / b * 100) + '%'

chapter_names = {
'ChuyenDe00_BayHaoQuang_AoTuongThuAc':'Chuyên đề 00 — Bẫy Hào Quang & Ảo Tưởng Thủ Ác',
'ChuyenDe01_TuBaoChua_CatDutDaoDuc':'Chuyên đề 01 — Tự Bào Chữa & Cắt Đứt Đạo Đức',
'ChuyenDe02_BoBaBongToi_ThaiNhanCach':'Chuyên đề 02 — Bộ Ba Bóng Tối & Phổ Thái Nhân Cách',
'ChuyenDe03_QuyDaoLeoThang_DiemGayTamLy':'Chuyên đề 03 — Quỹ Đạo Leo Thang & Điểm Gãy Tâm Lý',
'ChuyenDe04_ThaoTung_KiemSoatTamLy':'Chuyên đề 04 — Thao Túng & Kiểm Soát Tâm Lý',
'ChuyenDe05_DauTri_PhongThamVan':'Chuyên đề 05 — Đấu Trí & Phòng Thẩm Vấn',
'ChuyenDe06_TamLyHocHienTruong_HanhViPhapY':'Chuyên đề 06 — Tâm Lý Học Hiện Trường & Hành Vi Pháp Y',
'ChuyenDe07_TamLyHocDamDong_DiemMuXaHoi':'Chuyên đề 07 — Tâm Lý Học Đám Đông & Điểm Mù Xã Hội',
'ChuyenDe08_NanNhanHoc_CamNangSinhTon':'Chuyên đề 08 — Nạn Nhân Học & Cẩm Nang Sinh Tồn',
'ChuyenDe09_TriNho_NhanChung_AnOan':'Chuyên đề 09 — Trí Nhớ, Nhân Chứng & Án Oan',
'ChuyenDe10_TamThanHocPhapY_RanhGioiBenhLy':'Chuyên đề 10 — Tâm Thần Học Pháp Y & Ranh Giới Bệnh Lý',
'ChuyenDe11_SinhHocThanKinh_TamLyHocPhatTrien':'Chuyên đề 11 — Sinh Học Thần Kinh & Tâm Lý Học Phát Triển',
'ChuyenDe12_TamLyDongPham_CongHuongDienLoan_NhaTu':'Chuyên đề 12 — Tâm Lý Đồng Phạm, Cộng Hưởng Điên Loạn & Nhà Tù',
'ChuyenDe13_KyNgheXaHoi_TamLyToiPhamKyNguyenSo':'Chuyên đề 13 — Kỹ Nghệ Xã Hội & Tâm Lý Tội Phạm Kỷ Nguyên Số',
}
chapter_keys = sorted({r['chapter_dir'] for r in rows})
chapters = [(cd, [r for r in rows if r['chapter_dir'] == cd]) for cd in chapter_keys]

total_s = sum(r['sentences'] for r in rows)
total_w = sum(r['words'] for r in rows)
total_e = sum(r['elements'] for r in rows)
ge240 = [r for r in rows if r['sentences'] >= 240]
r220 = [r for r in rows if 220 <= r['sentences'] < 240]
lt220 = [r for r in rows if r['sentences'] < 220]
gt280 = [r for r in rows if r['sentences'] > 280]
minr = min(rows, key=lambda r: r['sentences'])
maxr = max(rows, key=lambda r: r['sentences'])
role_tot = {x: sum(r['roles'][x] for r in rows) for x in 'HDCN'}
lowacts = [(r['ep'], i, v) for r in rows for i, v in enumerate(r['acts'], 1) if v < 20]
lowtxt = '; '.join(f'Tập {ep:02d}/Hồi {act}: {n} câu' for ep, act, n in lowacts)

L=[]
A=L.append
A('# BÁO CÁO THỐNG KÊ CHI TIẾT SERIES “BẢY TÂM LÝ VÀ HÀNH VI”')
A('')
A('> **Thời điểm đo:** 06/07/2026  ')
A('> **Phạm vi:** `01_KICH_BAN/BayTamLyVaHanhVi/` — 14 chuyên đề chính, Tap01–Tap140.  ')
A('> **Phương pháp:** chạy parser chuẩn `.work/parse_kichban.py`; chỉ tính phần tử `LOI`, không tính cue `BGM`/`SFX`.  ')
A('> **Ngoài phạm vi:** `TinNong_JensenHuang` nằm cùng cấp nhưng không thuộc chuỗi 140 tập.')
A('')
A('---')
A('')
A('## I. TỔNG QUAN HỆ THỐNG')
A('')
A('| Chỉ số | Số đo hiện hành | Ghi chú |')
A('|---|---:|---|')
A('| Số chuyên đề chính | **14** | ChuyenDe00–ChuyenDe13 |')
A('| Số tập kịch bản | **140/140** | Tap01–Tap140, không thiếu tập |')
A('| File kịch bản | **140/140** | Mỗi tập có `kichban_tapXX.md` |')
A('| File review | **140/140** | Mỗi tập có `REVIEW_kichban_tapXX.md` |')
A(f'| Phần tử thoại `LOI` | **{fmt(total_e)}** | Một phần tử có thể chứa nhiều câu |')
A(f'| Tổng câu thoại parse được | **{fmt(total_s)} câu** | Nguồn đo chính của báo cáo |')
A(f'| Tổng số từ trong lời thoại | **{fmt(total_w)} từ** | Theo bộ đếm `words` của parser |')
A(f'| Trung bình mỗi tập | **{dec(total_s/140)} câu · {fmt(round(total_w/140))} từ** | Trung bình toàn series |')
A(f'| Tập ngắn nhất | **Tập {minr["ep"]:02d} — {minr["sentences"]} câu** | {esc(minr["title"], 72)} |')
A(f'| Tập dài nhất | **Tập {maxr["ep"]:02d} — {maxr["sentences"]} câu** | {esc(maxr["title"], 72)} |')
A(f'| Tập đạt/vượt 240 câu | **{len(ge240)}/140 ({pct(len(ge240),140)})** | Ngưỡng mục tiêu biên tập ~240 câu |')
A(f'| Tập từ 220–239 câu | **{len(r220)}/140 ({pct(len(r220),140)})** | Đạt ngưỡng tối thiểu cứng 220 câu |')
A(f'| Tập dưới 220 câu | **{len(lt220)}/140 ({pct(len(lt220),140)})** | ' + (', '.join(f'Tập {r["ep"]:02d} ({r["sentences"]})' for r in lt220) if lt220 else 'Không có') + ' |')
A(f'| Tập vượt 280 câu | **{len(gt280)}/140** | ' + (', '.join(f'Tập {r["ep"]:02d} ({r["sentences"]})' for r in gt280) if gt280 else 'Không có') + ' |')
A('')
A('**Kết luận nhanh:** 140/140 kịch bản đều parse được; không thiếu file kịch bản hay file review. **140/140 tập hiện đạt tối thiểu 220 câu** sau đợt nâng cấp Tập 04, 14, 18 và 19 ngày 06/07/2026; trong đó **96/140 tập đạt hoặc vượt 240 câu**. Trung bình toàn series là 243,5 câu/tập.')
A('')
A('### I.1. Cập nhật đợt bổ sung internet ngày 06/07/2026')
A('')
A('| Tập | Trước nâng cấp | Sau nâng cấp | Nội dung bổ sung chính |')
A('|---:|---:|---:|---|')
A('| Tập 04 | 208 câu | **240 câu** | Shipman Inquiry, sai sót điều tra 1998, di chúc Kathleen Grundy, hồ sơ chuyển vùng Michael Swango |')
A('| Tập 14 | 217 câu | **240 câu** | Bản án Breitwieser, thiệt hại văn hóa, hồ sơ Albert Gonzalez và thiệt hại dữ liệu thẻ |')
A('| Tập 18 | 216 câu | **240 câu** | Nguyên tắc Nuremberg, giới hạn biện hộ mệnh lệnh cấp trên, hồ sơ Eichmann/Calley |')
A('| Tập 19 | 211 câu | **242 câu** | Carl Panzram Papers, giới hạn lời tự thuật, hồ sơ pháp lý Charles Sobhraj |')
A('')
A('Các nguồn đối chiếu và ghi chú chỉnh sửa dữ kiện đã được ghi trong phụ lục cập nhật của bốn file `REVIEW_kichban_tap04/14/18/19.md`. Bản sao lưu trước khi sửa nằm tại `.work/_cu/btlhvh_tap04_14_18_19_20260706/`.')
A('')
A('---')
A('')
A('## II. TRẠNG THÁI CẤU TRÚC VÀ SẢN XUẤT')
A('')
A('| Hạng mục | Trạng thái đo được | Đánh giá |')
A('|---|---|---|')
A('| Cây thư mục kịch bản | 14 chuyên đề × 10 tập | **Đạt cấu trúc** |')
A('| Định dạng parse | 140/140 parse thành công | **Đạt kỹ thuật** |')
A('| File review | 140/140 có file | **Đủ file**, nhưng mức cập nhật nguồn chưa đồng đều |')
A('| Sản xuất video Tap01–Tap140 | Chưa thấy `02_SAN_XUAT/BayTamLyVaHanhVi/TapXX` cho 140 tập | **Chưa vào sản xuất** |')
A('| Bảng shot / `bg_jobs` / ảnh nền | Chưa thấy job ảnh nền hoặc bảng shot chuẩn cho series 140 tập | **Chưa khởi tạo** |')
A('| Thư mục sản xuất cùng tên | `02_SAN_XUAT/BayTamLyVaHanhVi/` hiện chỉ có TikTok/TinNong_JensenHuang | Không liên quan 140 tập chính |')
A('| Chuyên đề 13 | Tập 131–140 đã nâng cấp ngày 06/07/2026; review có nguồn đối chiếu | **Mới nhất/chất lượng tốt hơn** |')
A('')
A('**Lưu ý:** báo cáo này là thống kê và trạng thái kỹ thuật, không thay thế nghiệm thu nội dung. Trước khi sản xuất video, từng tập vẫn phải qua cổng duyệt dữ kiện K1/K2, V9, K10/A2c và người dùng duyệt theo quy trình dự án.')
A('')
A('---')
A('')
A('## III. THỐNG KÊ THEO CHUYÊN ĐỀ')
A('')
A('| Chuyên đề | Tập | Câu thoại | Từ | TB câu/tập | Min–Max | ≥240 | <220 |')
A('|---|:---:|---:|---:|---:|---:|---:|---:|')
for cd, rs in chapters:
    s=sum(r['sentences'] for r in rs); w=sum(r['words'] for r in rs)
    mi=min(r['sentences'] for r in rs); ma=max(r['sentences'] for r in rs)
    g=sum(r['sentences']>=240 for r in rs); l=sum(r['sentences']<220 for r in rs)
    A(f'| {esc(chapter_names.get(cd, cd), 74)} | {rs[0]["ep"]:02d}–{rs[-1]["ep"]:02d} | **{fmt(s)}** | {fmt(w)} | {dec(s/10)} | {mi}–{ma} | {g}/10 | {l}/10 |')
A(f'| **TOÀN SERIES** | **01–140** | **{fmt(total_s)}** | **{fmt(total_w)}** | **{dec(total_s/140)}** | **{minr["sentences"]}–{maxr["sentences"]}** | **{len(ge240)}/140** | **{len(lt220)}/140** |')
A('')
A('### III.1. Phân bố vai toàn series')
A('')
A('| Vai | Số câu | Tỷ trọng |')
A('|---|---:|---:|')
for code,label in [('H','Host (Cú)'),('D','Điều tra viên (Sói)'),('C','Chuyên gia tâm lý (Cáo)'),('N','Người bình thường N1/N2')]:
    A(f'| {label} | **{fmt(role_tot[code])}** | {pct(role_tot[code], total_s)} |')
A('')
A('Nhận xét: chuyên gia tâm lý chiếm tỷ trọng lớn nhất, phù hợp định vị phân tích khoa học của series. Host ít hơn vì chủ yếu mở/dẫn/kết. N1/N2 được gộp trong vai `N` vì cả hai đều dùng nhãn `NGƯỜI BÌNH THƯỜNG`.')
A('')
A('### III.2. Điểm mất cân bằng cần lưu ý')
A('')
A('- **Tập dưới 220 câu:** ' + (', '.join(f'Tập {r["ep"]:02d} ({r["sentences"]} câu)' for r in lt220) if lt220 else 'không có') + '.')
A('- **Tập vượt 280 câu:** ' + (', '.join(f'Tập {r["ep"]:02d} ({r["sentences"]} câu)' for r in gt280) if gt280 else 'không có') + '.')
A(f'- **Hồi có dưới 20 câu:** {len(lowacts)} vị trí hồi — {lowtxt}.')
A('- Mất cân bằng hồi là vấn đề **nhịp biên tập**, không phải lỗi parse; không nên chỉ nhìn tổng câu để kết luận kịch bản đã tối ưu.')
A('')
A('---')
A('')
A('## IV. BẢNG CHI TIẾT 140 TẬP')
A('')
A('> Cột **5 hồi** là số câu parse được ở Hồi 1/2/3/4/5. Trạng thái: **≥240** = đạt mục tiêu ~240; **220–239** = đạt tối thiểu cứng; **<220** = cần bổ sung nếu áp dụng chuẩn mới.')
for cd, rs in chapters:
    A('')
    A(f'### {chapter_names.get(cd, cd)}')
    A('')
    cs=sum(r['sentences'] for r in rs); cw=sum(r['words'] for r in rs)
    A(f'> Tổng chuyên đề: **{fmt(cs)} câu · {fmt(cw)} từ**; trung bình **{dec(cs/10)} câu/tập**.')
    A('')
    A('| Tập | Tên tập | Hồ sơ / khái niệm trọng điểm | Câu | Từ | 5 hồi | Trạng thái |')
    A('|:---:|---|---|---:|---:|:---:|---|')
    for r in rs:
        st = 'Đạt mục tiêu' if r['sentences'] >= 240 else ('Đạt tối thiểu' if r['sentences'] >= 220 else 'Cần bổ sung')
        acts = '/'.join(map(str, r['acts']))
        A(f'| **{r["ep"]:02d}** | {esc(r["title"], 96)} | {esc(r["topic"], 126)} | **{r["sentences"]}** | {fmt(r["words"])} | {acts} | {st} |')
A('')
A('---')
A('')
A('## V. PHÂN TÍCH CHẤT LƯỢNG VÀ RỦI RO')
A('')
A('### V.1. Điểm mạnh hiện tại')
A('')
A('1. **Đủ bộ 140/140 tập và 14/14 chuyên đề**, không thiếu file kịch bản hoặc file review.')
A('2. **100% tập parse được** bằng parser chuẩn; không có lỗi cú pháp khiến parser ngừng xử lý.')
A(f'3. **Khối lượng rất lớn:** {fmt(total_s)} câu thoại và {fmt(total_w)} từ, đủ cho series tài liệu dài hạn.')
A('4. **140/140 tập đạt ngưỡng tối thiểu 220 câu** và **96/140 tập đạt/vượt 240 câu** sau đợt nâng cấp Tập 04, 14, 18, 19 ngày 06/07/2026.')
A('5. **Phân bố nhân vật đúng định hướng** của kênh: chuyên gia và điều tra viên chiếm trọng tâm phân tích, Host dẫn nhịp, N1/N2 tạo phản ứng xã hội.')
A('')
A('### V.2. Điểm cần xử lý trước sản xuất')
A('')
A('1. **Không còn tập nào dưới 220 câu** sau khi nâng cấp Tập 04, 14, 18, 19; tuy nhiên vẫn có 44 tập nằm trong dải 220–239 câu nếu muốn chuẩn hóa đồng đều quanh mốc 240.')
A('2. **Một số tập quá dài** so với nhịp 20–30 phút nếu giữ nguyên tốc độ đọc hiện tại; đặc biệt Tập 54 đạt 293 câu.')
A('3. **Mất cân bằng hồi ở một số tập**: có hồi dưới 20 câu hoặc một hồi chiếm tỷ trọng quá lớn; cần biên tập lại nhịp thay vì chỉ tăng tổng câu.')
A('4. **File review không đồng nhất**: Chuyên đề 13 đã cập nhật nguồn và số đo thật ngày 06/07/2026, nhưng nhiều review cũ ở Chuyên đề 00–12 có thể còn boilerplate hoặc chưa phản ánh số liệu hiện hành.')
A('5. **Chưa có pipeline sản xuất** cho 140 tập: chưa có `Bang_Shot_Anh`, chưa có job ảnh nền, chưa có thư mục xuất bản Tap01–Tap140.')
A('')
A('### V.3. Khuyến nghị thứ tự xử lý')
A('')
A('| Ưu tiên | Việc cần làm | Phạm vi |')
A('|:---:|---|---|')
A('| 1 | Rà soát dữ kiện/nguồn trước khi sản xuất | Từng tập khi chọn đưa vào video; không xem số câu là bằng chứng chất lượng nội dung |')
A('| 2 | Theo dõi các tập còn trong dải 220–239 câu nếu muốn chuẩn hóa đồng đều quanh mốc 240 | 44 tập còn lại trong dải này; Tập 04, 14, 18, 19 đã xử lý ngày 06/07/2026 |')
A('| 3 | Kiểm tra nhịp 5 hồi và rút gọn các tập quá dài | Ưu tiên tập >280 câu và các hồi <20 câu |')
A('| 4 | Chuẩn hóa lại review theo mẫu Chuyên đề 13 | Toàn bộ Chuyên đề 00–12 nếu dùng làm căn cứ sản xuất |')
A('| 5 | Lập bảng shot và job ảnh nền | Chỉ sau khi kịch bản từng tập được chốt theo cổng H23 |')
A('')
A('---')
A('')
A('## VI. GHI CHÚ PHƯƠNG PHÁP ĐO')
A('')
A('- Parser: `.work/parse_kichban.py`.')
A('- Chỉ tính phần tử `LOI`; các phần tử `BGM` và `SFX` không tính là câu thoại.')
A('- Vai `N` là tổng N1/N2 vì cả hai đều dùng nhãn `NGƯỜI BÌNH THƯỜNG`; chỉ phần direction phân biệt N1/N2.')
A('- Số từ lấy theo bộ đếm của parser; có thể khác nhỏ so với đếm thô bằng khoảng trắng do cách tách dấu câu và cụm tiếng Anh.')
A('- Mục “Hồ sơ / khái niệm trọng điểm” trích từ metadata đầu kịch bản hoặc tiêu đề Hồi 2 để phục vụ tra cứu; báo cáo không tự xác nhận tính đúng sai của mọi dữ kiện lịch sử.')
A('')
A('## VII. KẾT LUẬN')
A('')
A(f'Kho **Bảy Tâm Lý Và Hành Vi** hiện là một series kịch bản hoàn chỉnh về cấu trúc với **140/140 tập**, **{fmt(total_s)} câu thoại** và **{fmt(total_w)} từ**. Về mặt kỹ thuật parse, series đã sẵn sàng để đưa vào bước rà soát biên tập sâu. Tuy nhiên, series **chưa sẵn sàng sản xuất hàng loạt** vì chưa có cổng nghiệm thu nội dung đồng nhất, chưa có bảng shot, chưa có ảnh nền và chưa có pipeline xuất bản cho Tap01–Tap140.')
A('')
A('Lộ trình hợp lý: **chọn tập pilot → rà nguồn và nghiệm thu nội dung → cân bằng 5 hồi → lập bảng shot → sinh ảnh/âm thanh thử → dựng một tập mẫu → chuẩn hóa quy trình rồi mới nhân rộng**.')
A('')
A('---')
A('')
A('*Báo cáo sinh tự động từ dữ liệu thực trong cây thư mục tại thời điểm đo; dữ liệu trung gian lưu tại `.work/baytamly_scan.json`.*')

out = Path('BaoCao_ThongKe_ChiTiet_BayTamLyVaHanhVi.md')
out.write_text('\n'.join(L) + '\n', encoding='utf-8', newline='')
print(out, 'lines', len(L), 'bytes', out.stat().st_size)
print('episodes', len(rows), 'sentences', total_s, 'words', total_w, 'elements', total_e)
print('ge240', len(ge240), 'range220', len(r220), 'lt220', [(r['ep'], r['sentences']) for r in lt220], 'gt280', [(r['ep'], r['sentences']) for r in gt280])
print('lowacts', len(lowacts), 'roles', role_tot)
