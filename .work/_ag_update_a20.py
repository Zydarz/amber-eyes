# -*- coding: utf-8 -*-
"""Cap nhat AGENTS.md: bo sung ket qua cuoi TK17/18 vao A20 + them luat A21 (YIN vector hoa).

Giu nguyen CRLF (dong 157/158 la bang tieng Viet co dau).
"""
import pathlib

P = pathlib.Path(__file__).resolve().parent.parent / "AGENTS.md"

A20_TAIL = (
    " **Kết quả cuối TK17/18 (19/12/2026)**: vòng 2 vá **14 take** (TK17) + **4 take** (TK18) "
    "⇒ **36/36 master đạt cổng** (LUFS −15,9…−16,1 · TP ≤ −1,5 dBFS · TK17 46,4–72,0 s · "
    "TK18 46,7–68,0 s · 0 câm > 0,3 s) · **G14 không trượt** ở cả hai tập (TK17 EN `N2` "
    "3,32 → **4,42 nc**) · TK17 = VI 2 / EN 2 / JA 12 FLAG (lỗi thật 1/1/6), "
    "TK18 = VI 0 / EN 1 / JA 10 FLAG (lỗi thật 0/1/4) · duck BGM −37,2…−42,7 dBFS (TK17) và "
    "−36,9…−43,1 dBFS (TK18) — cùng vùng mốc TK13 (−37,7 dBFS). |"
)

A21 = (
    "| **A21** | **Đo F0 (YIN) phải dùng bản VECTOR HOÁ — bản vòng lặp thuần numpy quá chậm và làm kẹt cả pipeline.** "
    "`.work/voxcpm_yin_f0.py` (hàm `yin`) phải tính hàm tương quan bằng **FFT** + `cumsum` cho tổng bình phương trượt, "
    "**KHÔNG** dùng vòng lặp `np.sum((f[:W]-f[t:t+W])**2)` cho từng `t` trên từng khung. Bắt buộc: ① **đối chiếu từng phần tử** "
    "với bản gốc (giữ `yin_ref()` trong file + `.work/voxcpm_yin_f0_ref.py` + `.work/_cu/voxcpm_yin_f0_goc.py`) — "
    "sai số F0 ≤ 0,001 Hz và **cùng số phần tử**; ② **hồi quy L9** trên QC đã công bố (TK15/TK16) ⇒ mọi giá trị "
    "F0 / G9 / G14 / cổng master **giống hệt**, `CanNghe_*` IDENTICAL; ③ **ghi cache F0 tăng dần** (checkpoint mỗi 20 file) "
    "để không mất công khi runtime khởi động lại | TikTok Tập 17 (19/12/2026): bản gốc chạy **10–30 s/file**, chỉ dùng "
    "~10 % CPU ⇒ 243 file take vòng 2 mất **~60 phút** và bị gián đoạn; bản vector hoá **0,3–0,6 s/file** "
    "(nhanh **19–27×**) ⇒ 243 file xong trong **85 s**. Kiểm chứng trên 7 file (2 master + 5 take): sai số lớn nhất "
    "**0,0006 Hz**, trung vị lệch ≤ 0,00003 Hz, cùng số phần tử. Hồi quy L9 (`qc.py --ep 15/16`): F0/G9/G14/cổng master "
    "giống hệt bản công bố, `CanNghe_*` IDENTICAL (khác biệt duy nhất là `cer_norm` EN của A20, không phải do YIN) |"
)


def main():
    raw = P.read_text(encoding="utf-8", newline="")
    assert "\r\n" in raw, "AGENTS.md phai dung CRLF"
    lines = raw.split("\r\n")
    idx = None
    for i, ln in enumerate(lines):
        if ln.startswith("| **A20** |"):
            idx = i
    assert idx is not None, "khong tim thay dong A20"
    ln = lines[idx]
    assert ln.rstrip().endswith("|"), "dong A20 khong ket thuc bang |"
    lines[idx] = ln.rstrip()[:-1].rstrip() + A20_TAIL
    # them dong A21 ngay sau A20
    lines.insert(idx + 1, A21)
    out = "\r\n".join(lines)
    P.write_text(out, encoding="utf-8", newline="")
    chk = P.read_text(encoding="utf-8", newline="")
    n_lf = chk.count("\n")
    n_crlf = chk.count("\r\n")
    print("dong moi:", len(chk.split("\r\n")))
    print("LF:", n_lf, "· CRLF:", n_crlf, "· khop:", n_lf == n_crlf)
    print("A21 co:", "**A21**" in chk)


if __name__ == "__main__":
    main()
