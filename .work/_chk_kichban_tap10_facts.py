import io, re, json

kich = io.open('01_KICH_BAN/Ho_So_Toi_Pham/Tap10/kichban_tap10_23102026.md', encoding='utf-8').read()

def show(keyword, ctx=1):
    print('=== ', keyword, ' ===')
    lines = kich.splitlines()
    hits = [i for i, l in enumerate(lines) if keyword.lower() in l.lower()]
    if not hits:
        print('   (KHONG co)')
    for i in hits:
        for j in range(max(0, i - ctx), min(len(lines), i + ctx + 1)):
            print('   ', lines[j][:220])
        print('   ---')

for k in ['mục sư', 'xưng tội', 'đệm nước', 'giọt nước', 'hợp đồng nô lệ',
          'The Company', 'Martin Seligman', 'đánh giá một sao', 'Hải Lâm', 'Fbi', 'FBI']:
    show(k)
