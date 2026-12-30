# -*- coding: utf-8 -*-
"""Tập 54: sinh 29 ảnh t54_a*_m* còn thiếu bằng Cloudflare FLUX.1 (dùng gen_images_cf_tap3739, bỏ qua ảnh đã có).
Chỉ ghi provenance cho ảnh SINH TRONG LƯỢT NÀY (giữ ngày của ảnh cũ). Chạy: py -3 .work/_gen_cf_t54_m29.py"""
import gen_images_cf_tap3739 as G
had = {p.stem for p in G.OUT.glob("t54_*.png") if G.image_ok(p)}
_up = G.update_provenance
def up(records, ep):
    new = [r for r in records if r["file"].split("/")[-1][:-4] not in had]
    if new: _up(new, ep)
G.update_provenance = up
G.run_episode("54")
