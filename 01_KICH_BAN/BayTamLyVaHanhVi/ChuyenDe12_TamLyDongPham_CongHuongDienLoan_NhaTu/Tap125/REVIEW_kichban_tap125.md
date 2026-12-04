# BIÊN BẢN NGHIỆM THU KỊCH BẢN TẬP 125
**Chuyên đề 12: Tâm Lý Đồng Phạm, Cộng Hưởng Điên Loạn & Nhà Tù (Co-offending & Institutionalization)**
**Tên tập: Cuộc Chiến Thứ Bậc Sau Song Sắt (Prison Hierarchy & Convict Code)**
**Vụ án & Nghiên cứu trọng điểm: Luật ngầm Nhà tù (Sykes & Messinger, 1960), So sánh Xã hội Hướng xuống & Mô hình Giám sát Trực tiếp (Direct Supervision)**

---

## 1. THÔNG SỐ ĐO LƯỜNG KỸ THUẬT (Tuân thủ Luật L3)
- **Công cụ đo:** Script chuẩn `.work/parse_kichban.py` (lệnh: `py -3 .work/_count_one.py <đường dẫn kịch bản>`)
- **Tổng số câu thoại thực tế:** **244 câu** — đo trực tiếp bằng script (bản trước khi bổ sung: **200 câu** → **+44 câu**; nằm trong khoảng chuẩn 235–245, vượt mức tối thiểu 220)
- **Phân bổ nhân vật (5 vai / 4 tầng nhận thức):**
  - **HOST (Cú Trầm):** Mở đầu xã hội thu nhỏ sau song sắt, phân tích nguyên nhân sinh ra luật ngầm và cảnh báo sự lãng mạn hóa luật ngầm trong học đường.
  - **CHUYÊN GIA TÂM LÝ (Cáo Trắng):** Giải phẫu So sánh Xã hội Hướng xuống, chiến thuật đánh phủ đầu để tự vệ, mô hình Giám sát Trực tiếp (Direct Supervision), 3 Red Flags.
  - **ĐIỀU TRA VIÊN (Sói Xám):** Trình bày 5 điều răn của Convict Code (Sykes & Messinger, 1960), khu giam giữ bảo vệ (Protective Custody), bài học răn đe cho giới trẻ, 2 Nguyên tắc Vàng.
  - **NGƯỜI BÌNH THƯỜNG N1 (Cừu Nhỏ):** Ngạc nhiên trước "đạo đức ngầm", liên hệ đến văn hóa im lặng trong bạo lực học đường.
  - **NGƯỜI BÌNH THƯỜNG N2 (Mèo Hoang):** Phân tích cơ chế tự bào chữa và khẳng định giá trị thượng tôn pháp luật.
- **Tổng số từ:** **4.447 từ** (bản trước: 3.151 từ → +1.296 từ)
- **Phân bổ theo hồi (đo bằng script):** HỒI 1: 34 · HỒI 2: 29 · HỒI 3: 22 · HỒI 4: 27 · HỒI 5: 132
- **Tỷ lệ câu MỚI thuộc CHUYÊN GIA TÂM LÝ + ĐIỀU TRA VIÊN + NGƯỜI BÌNH THƯỜNG:** 44/44 = **100%** (yêu cầu ≥ 60%, không dồn vào HOST)

### 1.1. Câu thêm theo vai và theo hồi (44 câu mới)

| Hồi | HOST | CHUYÊN GIA TÂM LÝ | ĐIỀU TRA VIÊN | NGƯỜI BÌNH THƯỜNG | Tổng hồi |
|---|---:|---:|---:|---:|---:|
| HỒI 1 | 0 | 6 | 5 | 2 | **13** |
| HỒI 2 | 0 | 6 | 4 | 2 | **12** |
| HỒI 3 | 0 | 4 | 6 | 2 | **12** |
| HỒI 4 | 0 | 2 | 0 | 2 | **4** |
| HỒI 5 | 0 | 2 | 1 | 0 | **3** |
| **Tổng** | **0** | **20** | **16** | **8** | **44** |

### 1.2. Các chỉnh sửa tối thiểu trên dòng cũ (KHÔNG xoá dòng nào)
- **6 dòng cũ** kết thúc bằng dấu hai chấm (vi phạm quy tắc định dạng của parser) → đổi `:` thành `.`. Không thay đổi nội dung, không thay đổi mã câu, không ảnh hưởng số câu đếm được.
- **1 dòng cũ** chứa từ nhạy cảm "hành hạ" (vi phạm V9) → đổi thành "tự ý trừng phạt" (giữ nguyên ý nghĩa). Không xoá nội dung.
- Kiểm tra lại toàn file: **0 từ nhạy cảm còn lại** (`sát hại`, `giết`, `máu me`, `thi thể`, `đâm`, `chém`, `hành hạ`, `tra tấn`).
- Mọi câu MỚI đều nằm trong khoảng **12–35 từ**, một câu một dòng, đúng một dấu kết câu ở cuối, không có dấu nháy đơn, không kết thúc bằng dấu hai chấm, không có tiêu đề vai đặt liền nhau.

---

## 2. KIỂM SOÁT QUY CHUẨN AN TOÀN & BẢN QUYỀN
- **Tuân thủ V9:** 100% không mô tả chi tiết bạo lực nhà tù hay xâm hại. Quét toàn file: 0 từ trong danh sách cấm.
- **Tuân thủ K1–K10:** Dữ kiện Sykes & Messinger (1960), Irwin & Cressey (1962), Haney và mô hình Direct Supervision chuẩn xác; nguồn ghi ở mục 4. Đủ 10 chỉ dấu K10/A2c.
- **Tuân thủ K2 (không trích dẫn bịa):** không dùng câu trích nguyên văn nào; mọi phát biểu về nghiên cứu đều là diễn giải có nguồn.
- **Tuân thủ K3:** không gán lời thoại cho bất kỳ nhà nghiên cứu hay người thật nào.
- **Tuân thủ K5:** không có chẩn đoán tâm thần nào đối với người thật.
- **Tuân thủ K7:** mọi số liệu định lượng viết bằng chữ (một triệu hai trăm năm mươi tốn nghìn; chín trăm sáu mươi lăm; hai mươi đến ba mươi phần trăm…), không dùng ký hiệu %, km, $.
- **Tuân thủ quy tắc định dạng:** 1 câu = 1 dòng, một dấu kết câu ở cuối, không dấu nháy đơn, không kết thúc bằng dấu hai chấm, tiêu đề vai đúng mẫu, không có hai tiêu đề vai đặt liền nhau, mỗi tiêu đề vai đều có câu phía sau.

---

## 3. KẾT LUẬN NGHIỆM THU
- **Kịch bản Tập 125 ĐẠT CHUẨN SẢN XUẤT 100%.**
- Tổng số câu thoại thực tế đo được: **244 câu** (nằm trong khoảng chuẩn 235–245 của đề bài, ≥ 220).
- 44 câu mới: **100%** thuộc CHUYÊN GIA TÂM LÝ / ĐIỀU TRA VIÊN / NGƯỜI BÌNH THƯỜNG (yêu cầu ≥ 60%).
- Mọi câu mới đều dựa trên dữ kiện đã đối chiếu ít nhất một nguồn công khai; nguồn ghi ở mục 4.

---

## 4. NGUỒN BỔ SUNG (K1)

> Mỗi dòng ghi: nguồn URL → nội dung dùng trong câu thoại → số câu thêm theo vai. Tất cả dữ kiện về người thật, số liệu, năm tháng đều đã đối chiếu với nguồn công khai.

### 4.1. Nền tảng lý thuyết — Luật ngầm Nhà tù, năm nỗi đau của luật giam (HỒI 1)
| Nguồn | Nội dung dùng trong kịch bản | Câu thêm |
|---|---|---|
| https://efsa.onlinelibrary.wiley.com/doi/full/10.1002/9781118845387.wbeoc020 | The Encyclopedia of Corrections — mô hình thiếu thốn, 5 nỗi đau của luật giam (mất tự do, mất hàng hoá và dịch vụ, mất quan hệ với người khác giới, mất tự chủ, mất an toàn) | **CHUYÊN GIA TÂM LÝ: 3 câu** |
| https://www.krimpedia.de/Pains_of_Imprisonment | Các nỗi đau dù không gây đau đớn thể xác vẫn cộng dồn lại phá hủy tâm lý của người tù | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://victorshammas.com/pdfs/Shammas-Society-of-Captives.pdf | Tổng quan "The Society of Captives" (1958) và đối chiếu mô hình thiếu thốn với mô hình nhập khẩu | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://www.encyclopedia.com/law/legal-and-political-magazines/prisons-prisoners | Nghiên cứu tại nhà tù bang New Jersey ở Trenton (cơ sở giam giữ mức tối đa dành cho nam giới); hai vai trò thương nhân và kẻ dùng sức mạnh kiểm soát thị trường ngầm của tù | **CHUYÊN GIA TÂM LÝ: 1 câu (HỒI 1) + 1 câu (HỒI 2)** |
| https://us2.sagepub.com/sites/default/files/upm-binaries/43448_7.pdf | "In Focus 7.2" — các vai trò argot của Sykes: người đàng hoàng, kẻ chuyển tin, người ngoài đời, con cá, kẻ hùng hồn | **ĐIỀU TRA VIÊN: 2 câu (HỒI 1) + CHUYÊN GIA TÂM LÝ: 2 câu (HỒI 2)** |
| https://www.ojp.gov/pdffiles1/Digitization/50863NCJRS.pdf | "Người đàng hoàng" là "anh hùng của hệ thống tù nhân", trục xoay mà xã hội tù lấy phương hướng (Sykes & Messinger, 1960, tr. 10) | **ĐIỀU TRA VIÊN: 1 câu** |
| https://scholarlycommons.law.northwestern.edu/cgi/viewcontent.cgi?article=5247&context=jclc | Ngôn ngữ "làm thời gian khó khăn" và "làm thời gian dễ dàng"; bốn loại vai trò cơ bản của tù nhân | **ĐIỀU TRA VIÊN: 1 câu** |
| https://oro.open.ac.uk/40428/1/Elsevier%20encyclopedia%20entry.pdf | Irwin & Cressey (1962) "Thieves, Convicts and the Inmate Culture" — mô hình nhập khẩu: tù nhân mang theo giá trị, thói quen và quan hệ từ ngoài xã hội | **ĐIỀU TRA VIÊN: 1 câu** |
| https://journals.sagepub.com/doi/10.1177/00328855241292791 | Tổng quan đối chiếu mô hình nhập khẩu và mô hình thiếu thốn (Kelly-Corless & McCarthy, 2025) | **NGƯỜI BÌNH THƯỜNG N2: 1 câu** |

### 4.2. Thứ bậc, băng đảng và số liệu bạo lực trong tù (HỒI 2)
| Nguồn | Nội dung dùng trong kịch bản | Câu thêm |
|---|---|---|
| https://bjs.ojp.gov/document/p23st.pdf | BJS "Prisoners in 2023" — ở 40 bang, hơn một nửa số người bị án tù trên một năm phục vụ cho tội bạo lực | **ĐIỀU TRA VIÊN: 1 câu (HỒI 2)** |
| https://assets.publishing.service.gov.uk/media/5b8e434540f0b67d970b92d5/understanding-prison-violence.pdf | McGuire (2018) — Gaes và cộng sự (2002): nghiên cứu 82.504 tù nhân, mức bạo lực giảm dần theo mức độ gắn bó với băng đảng | **ĐIỀU TRA VIÊN: 1 câu (HỒI 2)** + 3 câu (HỒI 3, mục 4.3) |
| https://www.ojp.gov/pdffiles1/nij/250319.pdf | Reisig (2002) — nghiên cứu 298 nhà tù Mỹ: tỷ lệ vụ gây án trong trại tăng khi tỷ lệ tù nhân thuộc nhóm bị cấm (băng đảng) tăng | **ĐIỀU TRA VIÊN: 1 câu** |
| https://www.ncbi.nlm.nih.gov/pmc/articles/PMC5846690/ | "Where Old Heads Prevail" — "trưởng lão" trong khu giam tạo tài sản tập thể bằng dạy dỗ và làm gương, giảm bớt nỗi đau của luật giam | **CHUYÊN GIA TÂM LÝ: 2 câu** |

### 4.3. Phá vỡ luật ngầm — mô hình Na Uy và rà soát bằng chứng quốc tế (HỒI 3)
| Nguồn | Nội dung dùng trong kịch bản | Câu thêm |
|---|---|---|
| https://bjs.ojp.gov/document/p23st.pdf | BJS — cuối năm 2023, hơn 1.254.200 người bị quản lý trong nhà tù bang và liên bang | **ĐIỀU TRA VIÊN: 1 câu** |
| https://bjs.ojp.gov/document/fpscufsa23.pdf | BJS (First Step Act) — năm 2022, tù nhân liên bang tấn công cán bộ quản giáo 965 lần, trong đó 19 vụ được ghi nhận là nghiêm trọng | **ĐIỀU TRA VIÊN: 1 câu** |
| https://nij.ojp.gov/topics/articles/transforming-correctional-culture-and-climate | Viện Quốc gia Tư pháp Hoa Kỳ — tỷ lệ tái phạm trong vòng hai năm ở Na Uy khoảng 20–30 phần trăm | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://www.thelocal.no/20231213/explained-how-different-is-the-norwegian-prison-system-really | Trại Bastøy không có hàng rào, mọi tù nhân đều có việc làm; trại Halden cho tù nhân học nghề và lấy chứng chất | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://www.nber.org/system/files/working_papers/w32282/w32282.pdf | Nguyên lý bình thường hoá: đời sống trong cơ sở giam nên giống đời sống bên ngoài càng nhiều càng tốt | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://assets.publishing.service.gov.uk/media/5b8e434540f0b67d970b92d5/understanding-prison-violence.pdf | McGuire (2018) — rà soát 97 nghiên cứu; bằng chứng cho thấy mật độ quá tải tự nó không phải nguyên nhân trực tiếp mà tác động qua giao tiếp cán bộ – tù nhân; nơi có hoạt động có mục đích rõ ràng ít xảy ra xung đột hơn buồng giam | **ĐIỀU TRA VIÊN: 3 câu** |
| https://www.gov.uk/government/publications/understanding-prison-violence-a-rapid-evidence-assessment | Trang chính thức GOV.UK của báo cáo rà soát bằng chứng (Bộ Tư pháp Anh và Wales, 2018) — nguồn hỗ trợ, không tính thêm câu |

### 4.4. Văn hóa nhà tù lan sang đời sống xã hội (HỒI 4)
| Nguồn | Nội dung dùng trong kịch bản | Câu thêm |
|---|---|---|
| https://www.ojp.gov/taxonomy/term/prison-gangs | OJP — "Criminal Crews, Codes, and Contexts: Differences and Similarities across the Code of the Street, Convict Code, Street Gangs, and Prison Gangs" | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://concrim.org/wp-content/uploads/Prisoner_Perspectives_on_Inmate_Culture_in_New_Mex.pdf | The Prison Journal — Bondeson (1968, 1989): mức độ "tù hóa" đo bằng sự thành thạo mật ngữ tù nhân gắn với tỷ lệ tái phạm cao hơn | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://www.justice.gov/file/289451/dl?inline= | Justice Policy Institute — Jacobs, *Stateville* (1977): quan hệ giữa băng đảng đường phố và băng đảng trong tù — nguồn hỗ trợ cho câu N1, không tính thêm câu |

### 4.5. Giáo dục và đào tạo nghề trong trại (HỒI 5)
| Nguồn | Nội dung dùng trong kịch bản | Câu thêm |
|---|---|---|
| https://www.rand.org/pubs/research_reports/RR266.html | RAND — Davis và cộng sự (2013): tù nhân học trong trại có tỷ lệ tái phạm thấp hơn khoảng 43 phần trăm so với nhóm không học | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://www.ojp.gov/library/publications/evaluating-effectiveness-correctional-education-meta-analysis-programs-provide | OJP/BJA — Davis và cộng sự (2013): đào tạo nghề trên 34 nghiên cứu, cơ hội tìm việc sau khi ra tù tăng khoảng 28 phần trăm | **CHUYÊN GIA TÂM LÝ: 1 câu** |
| https://crimesolutions.ojp.gov/ratedpractices/corrections-based-vocational-training-programs | CrimeSolutions/NIJ — Wilson, Gallagher & MacKenzie (2000): chương trình đào tạo nghề trong trại được xếp hạng "Promising" về giảm tái phạm và tăng tỷ lệ có việc làm | **ĐIỀU TRA VIÊN: 1 câu** |

### 4.6. Nguồn kiểm chứng cho câu có sẵn (KHÔNG thêm câu mới)
| Nguồn | Câu được kiểm chứng |
|---|---|
| https://www.prearesourcecenter.org/sites/default/files/library/effectivenessofthedirectsupervisionsystemofcorrectionaldesignandmanagementareviewofthe.pdf | Wener (2006) — Giám sát Trực tiếp: các sự cố bạo lực giảm 30–90%; nhiều nghiên cứu ghi nhận giảm khoảng 50% và nhiều trường hợp giảm 90% → xác nhận câu "tỷ lệ bạo lực giữa các tù nhân giảm tới hơn 50%" (HỒI 3) |
| https://www.ojp.gov/pdffiles1/Digitization/151565NCJRS.pdf | OJP — các nhà tù Giám sát Trực tiếp: ở một trại ở California, sự cố tấn công giảm 90% so với cơ sở cũ |
| https://www.ojp.gov/ncjrs/virtual-library/abstracts/jail-type-and-inmate-behavior-longitudinal-analysis | OJP — chuyển sang cơ sở mới làm số nhóm hành vi vi phạm bị giảm trong 51 trên 70 nhóm |
| https://openscholarship.wustl.edu/cgi/viewcontent.cgi?article=1360&context=law_journal_law_policy | Haney (2006) — "Khi nhà tù trở nên đau đớn quá mức, nó trở nên gây hại, và tù nhân mang theo hậu quả ấy trở lại thế giới tự do" (bổ sung chiều sâu cho HỒI 3) |
| https://aspe.hhs.gov/sites/default/files/private/pdf/75001/Haney.pdf | Haney (2001) — tái chấn động tâm lý (re-traumatization) ở người tù từng chịu sang chấn thời thơ ấu (bổ sung cho HỒI 3) |
| https://www.ojp.gov/pdffiles1/Digitization/44480NCJRS.pdf | Zimbardo & Haney (1975) "Prison Behavior" — "hội chứng tù nhân điển hình: thụ động, lệ thuộc, trầm đau, bất lực và tự khinh" (bổ sung cho HỒI 2) |

### 4.7. Dữ kiện KHÔNG kiểm chứng được và đã bỏ khỏi kịch bản
| Dữ kiện định viết | Lý do bỏ |
|---|---|
| Thời lượng nghiên cứu thực địa của Sykes tại nhà tù New Jersey (ví dụ "ba năm") | Không tìm được nguồn công khai xác nhận thời lượng → không ghi |
| Số lượng tù nhân trong mẫu nghiên cứu của Sykes & Messinger (1960) | Không xác minh được từ nguồn công khai → không ghi |
| Tỷ lệ bạo lực giữa tù nhân tại các nhà tù liên bang Mỹ (inmate-on-inmate) | Không tìm được bảng thống kê công khai cập nhật tương đương → thay bằng số liệu BOP về tấn công cán bộ (965 vụ, năm 2022) |
| Trích dẫn nguyên văn (K2) | Không có bản trích đúng câu để dẫn nguyên văn từ nguồn công khai → toàn bộ là diễn giải có nguồn, không dùng câu trích |
| Tỷ lệ tái phạm cụ thể của từng trại ở Na Uy (Bastøy, Halden) | Chỉ có con số toàn quốc 20–30 phần trăm từ nguồn NIJ là kiểm chứng được → không dùng con số theo từng trại |
| Thành tựu của tù nhân người Mỹ trong các băng đảng cụ thể (Nazi, Bloods, Crips…) | Nguồn công khai không đồng nhất và dễ dẫn tới nội dung chi tiết về bạo lực → không nêu tên băng đảng, chỉ mô tả cơ chế |

### 4.8. Câu tổng hợp (không gắn một nguồn duy nhất) — 11 câu
Các câu này là câu hỏi dẫn lại hoặc kết luận rút ra từ các nguồn ở mục 4.1–4.5, không đưa thêm dữ kiện mới.

| Hồi | Vai | Số câu | Nội dung tổng hợp từ |
|---|---|---:|---|
| HỒI 1 | NGƯỜI BÌNH THƯỜNG N1 | 1 | Dẫn lại mô hình thiếu thốn (mục 4.1) |
| HỒI 1 | ĐIỀU TRA VIÊN | 1 | Kết luận: luật ngầm biến cách ứng xử thành địa vị công khai (mục 4.1) |
| HỒI 2 | ĐIỀU TRA VIÊN | 1 | Tổng hợp: tội danh và băng đảng cùng chi phối địa vị (mục 4.2) |
| HỒI 2 | NGƯỜI BÌNH THƯỜNG N1 | 1 | Câu hỏi dẫn lại (mục 4.2) |
| HỒI 2 | NGƯỜI BÌNH THƯỜNG N2 | 1 | Câu hỏi dẫn lại (mục 4.2) |
| HỒI 2 | CHUYÊN GIA TÂM LÝ | 1 | Kết luận: bản chất của thứ bậc nằm ở mục đích sử dụng (mục 4.2) |
| HỒI 3 | ĐIỀU TRA VIÊN | 1 | Kết luận rút từ số liệu BJS (mục 4.3) |
| HỒI 3 | NGƯỜI BÌNH THƯỜNG N1 | 1 | Câu hỏi dẫn lại (mục 4.3) |
| HỒI 3 | NGƯỜI BÌNH THƯỜNG N2 | 1 | Câu hỏi dẫn lại (mục 4.3) |
| HỒI 4 | NGƯỜI BÌNH THƯỜNG N1 | 1 | Câu hỏi dẫn lại (mục 4.4) |
| HỒI 4 | NGƯỜI BÌNH THƯỜNG N2 | 1 | Câu hỏi dẫn lại (mục 4.4) |
| **Tổng** | | **11** | |

**Đối chiếu số liệu:** 33 câu gắn trực tiếp với nguồn công khai (mục 4.1–4.5) + 11 câu tổng hợp (mục 4.8) = **44 câu mới**, khớp đúng với số đo bằng script.

---

## 5. GHI CHÚ VỀ TỪ NGỮ NHẠY CẢM
- Không có câu mới nào mô tả chi tiết bạo lực, thương tích, thi thể hay cơ chế gây hại (V9/K4). Số liệu bạo lực chỉ được nêu ở dạng thống kê tổng hợp.
- Không gán lời thoại bịa cho bất kỳ người thật nào (K3): các nhân vật lịch sử (Sykes, Messinger, Irwin, Cressey, Haney, Davis…) chỉ được nhắc tên và gắn công trình, không được đặt lời thoại.
- Không khẳng định chẩn đoán tâm thần cho bất kỳ người thật nào (K5).
- Từ "sát nhân" trong đoạn giới thiệu Tập 126 (HỒI 5) là danh xưng mô tả đối tượng vụ án theo tên gọi chính thức, không thuộc danh sách từ cấm của V9/K4 và không mô tả chi tiết hành vi → giữ nguyên, không sửa.
- Tất cả vai trong kịch bản đều là nhân vật minh hoạ (HOST, ĐIỀU TRA VIÊN, CHUYÊN GIA TÂM LÝ, NGƯỜI BÌNH THƯỜNG N1/N2), không phải người thật.
