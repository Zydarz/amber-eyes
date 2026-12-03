import json

acts = {
    1: {
        'title': 'HỒI 1: BÓNG MA CỬA NGÂN HÀNG & CHUỖI ÁN MẠNG LIÊN TỈNH TÁM NĂM',
        'scenes': [
            ('yangtze_night_aerial', 'Toàn cảnh đô thị ven sông Trường Giang về đêm', 'aerial night view of misty Chinese riverfront metropolis along the Yangtze River, amber streetlights reflecting on dark water'),
            ('bank_glass_entrance', 'Cửa kính phòng giao dịch ngân hàng giờ cao điểm', 'exterior of a modern city bank glass entrance during overcast day, commuters as dark silhouettes'),
            ('lone_cap_watcher', 'Bóng người đội mũ lưỡi trai đứng quan sát trước cửa ngân hàng', 'dark silhouette of a man in a peaked cap pulled low standing still in foreground shadows watching a bank door'),
            ('jiangbei_2004_rain', 'Vụ án đầu tiên 22/04/2004 tại quận Giang Bắc, Trùng Khánh', 'rainy concrete sidewalk outside a 2004 Chongqing bank, two female silhouettes near the steps and a shadowed figure emerging'),
            ('cash_bag_snatch_shadow', 'Khoảnh khắc tước đoạt túi tiền trong tích tắc', 'dramatic ink shadow of a lone figure grabbing a dark bag on a misty urban pavement, no gore'),
            ('calm_walk_crowd_panic', 'Hung thủ đi bộ thản nhiên ngược dòng người hoảng loạn', 'crowded street from behind, calm silhouette with a black cloth bag walking away while blurred crowd silhouettes scatter'),
            ('changsha_2009_gate', 'Vụ tấn công lính gác cổng quân đội 19/03/2009 tại Trường Sa', 'dim night scene at a quiet concrete gatehouse in Changsha, long shadow of a lone intruder creeping along the wall'),
            ('changsha_2010_securities', 'Vụ án 25/10/2010 trước tòa nhà công ty chứng khoán Trường Sa', 'overcast morning outside a tall financial building in Changsha, lone silhouette walking briskly past parked cars'),
            ('changsha_2011_bank_alley', 'Vụ án 28/06/2011 gần chi nhánh ngân hàng Trường Sa', 'narrow urban street beside a bank branch in Changsha, harsh midday shadows, abandoned briefcase on pavement'),
            ('nanjing_2012_daylight', 'Vụ án 06/01/2012 tại Nam Kinh — Án số 1 toàn quốc', 'busy winter street in Nanjing outside a bank, flashing red and blue police lights reflecting on wet asphalt'),
            ('police_cordon_tape', 'Hiện trường được phong tỏa với dải băng cảnh sát', 'wide shot of yellow police cordon tape stretched across a wet city sidewalk, investigator silhouettes inspecting the ground'),
            ('cctv_monitor_wall', 'Phòng điều tra trích xuất hàng nghìn giờ camera an ninh', 'dark police investigation room, glowing wall of monochrome CCTV monitors showing grainy silhouettes in a peaked cap'),
            ('detective_analyzing_map', 'Điều tra viên phân tích bản đồ trục giao thông sông Trường Giang', 'darkened briefing room, detective silhouette leaning over a lit table map of Yangtze River cities with red pins'),
            ('public_bus_escape', 'Hung thủ lên xe buýt công cộng xóa dấu vết', 'dimly lit city bus stop at dusk, dark silhouette stepping onto a public bus to blend with commuters'),
            ('wanted_poster_pillar', 'Áp phích truy nã dán tại bến xe và nhà ga', 'misty bus terminal pillar with a blank wanted poster silhouette, citizens walking past in cold slate-blue light'),
            ('witness_trembling_view', 'Góc nhìn nhân chứng đứng đợi xe cách cửa ngân hàng', 'eye-level view from behind a bus shelter glass, dark silhouettes reacting to a sudden commotion across the street'),
        ]
    },
    2: {
        'title': 'HỒI 2: CHÂN DUNG CON SÓI ĐƠN ĐỘC & SỰ CÔ LẬP CẢM XÚC TUYỆT ĐỐI',
        'scenes': [
            ('shapingba_hills_mist', 'Ngôi làng nghèo ven sông Gia Lăng, Sa Bình Bá, Trùng Khánh', 'rugged limestone hills and mist-shrouded rural village near Jialing River in Chongqing, weathered stone houses'),
            ('isolated_boy_window', 'Tuổi thơ khép kín, ngồi một mình bên cửa sổ mưa', 'dim wooden room interior, small dark silhouette of a boy sitting alone by a rain-streaked window'),
            ('old_novels_table', 'Chồng tiểu thuyết võ hiệp cũ trên bàn gỗ thô', 'close-up of worn paperback books stacked on a rough wooden table under a single dim amber lamp, no readable text'),
            ('prison_bars_1995', 'Tiền án tàng trữ vũ khí trái phép năm 1995', 'stark monochrome prison cell interior, heavy iron bars casting long geometric shadows across a concrete floor'),
            ('border_smuggling_fog', 'Vùng biên giới phía nam năm 2005, tiếp cận vũ khí nóng', 'dense fog over a dark mountainous borderland at night, two shadowy silhouettes exchanging a heavy metal case'),
            ('broken_home_departure', 'Cắt đứt liên kết với gia đình, vợ cũ và con nhỏ', 'silhouette of a man walking away down a dark dirt path at twilight, leaving a dimly lit house behind'),
            ('lone_wolf_cliff_symbol', 'Biểu tượng tâm lý Sói đơn độc nhìn xuống đô thị', 'surreal psychological symbolism, a lone dark wolf silhouette on a jagged cliff overlooking a glowing city below'),
            ('predator_jungle_metaphor', 'Thế giới quan méo mó: xã hội như khu rừng săn mồi', 'dark abstract forest of towering concrete pillars resembling trees, lone predator silhouette stalking in deep shadow'),
            ('no_phone_no_trace', 'Nguyên tắc chia ngăn: không điện thoại, không thẻ ngân hàng', 'close-up of an empty wooden table with a cut telephone cord and blank dark shadows, symbolism of total isolation'),
            ('mountain_cave_shelter', 'Ngủ lại trong hang đá hoang sơ trên sườn núi', 'interior of a dark rocky mountain cave looking out at misty pines, small backpack and canteen on a stone'),
            ('hillside_cemetery_night', 'Ẩn náu qua đêm tại nghĩa trang vắng trên sườn núi', 'misty hillside cemetery at midnight, weathered stone markers in cold moonlight, lone silhouette resting in shadow'),
            ('abandoned_building_site', 'Công trình xây dựng bỏ hoang làm nơi trú ẩn tạm thời', 'unfinished concrete building skeleton at dusk, exposed rebar and deep shadows, lone figure sitting on a ledge'),
            ('dry_rations_canteen', 'Ăn lương khô, uống nước suối duy trì thể lực', 'close-up of simple dry rations and a metal water canteen on a mossy rock beside a mountain stream'),
            ('discarded_shoes_alley', 'Thay đổi trang phục, vứt bỏ giày dép cũ sau mỗi phi vụ', 'narrow back alley at night, discarded dark jacket and worn shoes near a shadowy dumpster, wet cobblestones'),
            ('bus_passenger_disguise', 'Vẻ ngoài bình dị như người lao động nghèo trên xe buýt', 'inside a dimly lit public bus at dusk, dark silhouette of an ordinary passenger sitting quietly by the window'),
            ('frozen_emotion_mirror', 'Tâm hồn đóng băng trước nỗi đau của đồng loại', 'symbolic cracked mirror reflecting only a dark featureless silhouette against a cold slate-blue background'),
        ]
    },
    3: {
        'title': 'HỒI 3: CUỘC VÂY BẮT LỊCH SỬ TẠI NÚI CA LẠC',
        'scenes': [
            ('shapingba_aug10_morning', 'Sáng 10/08/2012 tại quận Sa Bình Bá, Trùng Khánh', 'harsh morning sunlight over a Chongqing street and railway overpass, flashing patrol car lights in the distance'),
            ('railway_station_tribute', 'Khu vực nhà ga đường sắt nơi cảnh sát Chu Ngạn Siêu hy sinh', 'quiet railway platform in Chongqing under overcast sky, single amber lantern light casting long lonely shadows'),
            ('geleshan_aerial_ridge', 'Toàn cảnh dãy núi Ca Lạc hiểm trở sát thành phố', 'sprawling green-black ridges of Geleshan Mountain under a blazing amber summer sky, dramatic ink clouds'),
            ('ten_thousand_cordon', 'Hơn một vạn lực lượng thiết lập vòng vây thép quanh núi', 'lines of armed police silhouettes and patrol vehicles forming a tight perimeter along winding mountain roads'),
            ('heatwave_checkpoint', 'Chốt kiểm soát dưới cái nắng gay gắt trên 40 độ C', 'roadside checkpoint under intense golden heat haze, silhouettes of officers standing guard beside barriers'),
            ('police_dogs_trail', 'Chó nghiệp vụ tinh nhuệ rà soát từng tuyến đường mòn', 'dark silhouettes of police handlers with tracking dogs moving through dense mountain brush at dusk'),
            ('helicopter_searchlight', 'Trực thăng cảnh sát rà soát tầm nhiệt suốt ngày đêm', 'night sky over rugged forested mountain, police helicopters hovering with powerful searchlight beams cutting mist'),
            ('cave_search_team', 'Tổ trinh sát kiểm tra từng hang động tự nhiên trên núi', 'officers with flashlights entering a dark limestone cave mouth overgrown with vines on Geleshan Mountain'),
            ('nervous_city_streets', 'Không khí lo âu bao trùm khu dân cư Sa Bình Bá', 'quiet residential street in Shapingba at dusk, closed shutters and few silhouettes hurrying indoors'),
            ('command_center_phones', 'Trung tâm chỉ huy tiếp nhận hàng trăm tin báo mỗi ngày', 'dark police command room illuminated by glowing wall maps and silhouettes of officers on telephones'),
            ('dry_creek_escape', 'Chu Khắc Hoa lợi dụng khe suối cạn luồn lách qua vòng vây', 'dry rocky creek bed in a dark ravine at midnight, lone crouched silhouette slipping silently between boulders'),
            ('return_to_suburbs', 'Quay trở lại ẩn náu tại khu vực dân cư vùng ven', 'dimly lit suburban alley on the outskirts of Chongqing at night, lone shadow hugging the brick wall'),
            ('cornered_spotlight_circle', 'Tâm lý dồn vào chân tường, vòng vây siết chặt', 'symbolic dark human silhouette trapped inside a narrowing circle of harsh red and blue spotlight beams'),
            ('sleepless_paranoia_room', 'Trạng thái căng thẳng cực độ, mất ngủ nhiều ngày liền', 'cramped dark room interior, lone silhouette peering nervously through dusty window blinds at streetlamps below'),
            ('street_surveillance_eye', 'Hệ thống giám sát đô thị và tổ trinh sát mật phục', 'high-angle street view through a surveillance lens frame, dark silhouettes walking on wet pavement below'),
            ('countdown_to_dawn', 'Đêm cuối cùng trước khi bình minh ngày 14/08/2012 ló rạng', 'deep indigo pre-dawn sky over Chongqing rooftops, faint amber glow on the horizon, quiet tension'),
        ]
    },
    4: {
        'title': 'HỒI 4: ĐẤU SÚNG CHỚP NHOÁNG TRONG NGÕ HẸM ĐỒNG THOẠI PHƯỜNG',
        'scenes': [
            ('tongjiaqiao_dawn_fog', 'Rạng sáng 14/08/2012 tại Đồng Thoại Phường trong màn sương mờ', 'misty dawn in an old narrow neighborhood alley in Chongqing near a brick factory wall, damp stone pavement'),
            ('leather_factory_wall', 'Bức tường xưởng sản xuất giày da yên tĩnh lúc 6 giờ 40 sáng', 'weathered brick wall of a small shoe factory in early morning fog, single fading streetlamp'),
            ('plainclothes_detectives', 'Hai trinh sát Vương Hiểu Du và Trương Tấn cải trang tuần tra', 'two plainclothes detective silhouettes walking calmly down a misty morning street, alert posture'),
            ('limping_suspect_ahead', 'Phát hiện người đàn ông đeo kính đen, dáng đi hơi khập khiễng', 'view from behind two detectives watching a lone man silhouette ahead wearing dark glasses and carrying a bag'),
            ('sharp_turn_into_alley', 'Đối tượng bất ngờ quay phắt người rẽ vào con ngõ nhỏ', 'lone silhouette turning abruptly into a narrow dark brick alleyway, long morning shadows'),
            ('three_meter_alleyway', 'Không gian ngõ hẹp chưa đầy ba mét không có vật che chắn', 'claustrophobic narrow brick alleyway less than three meters wide, dramatic low-angle perspective'),
            ('detectives_closing_in', 'Hai chiến sĩ công an bám sát và hô lớn yêu cầu kiểm tra', 'two officer silhouettes advancing firmly into the narrow alley, tense standoff buildup'),
            ('sudden_draw_shadow', 'Chu Khắc Hoa bất ngờ rút súng chống trả quyết liệt', 'dramatic silhouette of a cornered figure spinning around in deep shadow, high-contrast ink lines, no gore'),
            ('muzzle_flash_alley', 'Loạt đạn chớp nhoáng xé toạc sự tĩnh lặng buổi sớm mai', 'bright amber muzzle flashes illuminating narrow brick walls in stark black-and-white contrast, no gore'),
            ('ghost_falls_finale', 'Bóng ma gây ám ảnh suốt tám năm gục ngã tại chỗ', 'wide low-angle shot of the empty narrow alley after the confrontation, morning mist clearing, no gore'),
            ('pistol_on_cobbles', 'Khẩu súng rơi xuống mặt đường đá ẩm ướt', 'close-up of wet cobblestones in a Chongqing alley, a dark pistol lying on the ground under cold morning light'),
            ('map_and_ammo_evidence', 'Thu giữ bản đồ khu vực Trùng Khánh và đạn dự phòng trong túi vải đen', 'evidence table under bright overhead lamp showing a black cloth bag and folded city map silhouette, no text'),
            ('police_cars_arriving', 'Lực lượng chức năng phong tỏa hiện trường Đồng Thoại Phường', 'flashing police patrol cars parked at the mouth of a narrow neighborhood alley in early morning light'),
            ('relieved_neighbors_balcony', 'Người dân khu phố vỡ òa nhẹ nhõm sau nhiều ngày mất ngủ', 'silhouettes of relieved residents standing on apartment balconies looking down at the quiet street'),
            ('ego_collapse_symbol', 'Sự sụp đổ tất yếu của cái tôi bệnh hoạn chống đối xã hội', 'symbolic shattered stone monolith in a dark void, warm morning light breaking through from behind'),
            ('sunrise_over_chongqing', 'Ánh bình minh ngày 14/08/2012 xua tan bóng tối gần một thập kỷ', 'warm golden sunrise breaking through clouds over Chongqing rooftops and the Yangtze River'),
        ]
    },
    5: {
        'title': 'HỒI 5: BÀI HỌC CẢNH GIÁC TRƯỚC TỘI PHẠM VŨ TRANG TÁO TỢN',
        'scenes': [
            ('peaceful_yangtze_day', 'Sự bình yên trở lại trên các đô thị ven sông Trường Giang', 'bright peaceful morning over a modern Chinese riverfront city, calm water and clear sky'),
            ('hero_recognition_symbol', 'Biểu tượng vinh danh tinh thần dũng cảm của lực lượng công an', 'clean minimalist graphic novel illustration of a police badge silhouette bathed in warm amber light'),
            ('modern_bank_interior', 'Nâng cấp toàn diện quy chuẩn an ninh ngân hàng hiện đại', 'sleek modern bank interior with glass barriers, bright clean lighting, and security guard silhouettes'),
            ('smart_cctv_network', 'Hệ thống camera giám sát thông minh phủ khắp đô thị', 'clean modern street intersection with sleek surveillance cameras mounted on poles under clear sky'),
            ('panic_button_desk', 'Hệ thống báo động khẩn cấp kết nối trực tiếp cơ quan công an', 'close-up of a modern bank teller counter with a discreet red alarm button under glass, clean lighting'),
            ('cashless_payment_phone', 'Ưu tiên phương thức thanh toán điện tử không dùng tiền mặt', 'clean minimalist shot of a silhouette hand holding a glowing smartphone near a contactless payment terminal, no text'),
            ('escort_outside_bank', 'Đi cùng người thân và bố trí phương tiện đón trả sát cửa ngân hàng', 'modern bank exit in daylight, two silhouettes walking together safely toward a waiting car parked outside'),
            ('pause_and_observe', 'Thói quen quan sát không gian xung quanh trước khi rời phòng giao dịch', 'view from inside a bank glass door looking out, cautious citizen silhouette pausing to scan the street'),
            ('spot_suspicious_figure', 'Phát hiện đối tượng lảng vảng che kín mặt thì quay lại bên trong', 'citizen silhouette turning back toward a security guard inside after spotting a hooded figure near a pillar'),
            ('security_guard_alert', 'Báo ngay cho lực lượng bảo vệ khi thấy dấu hiệu khả nghi', 'silhouette of a citizen speaking to a uniformed bank security guard inside a bright lobby'),
            ('preserve_life_first', 'Nguyên tắc tối thượng: bảo toàn tính mạng lên trên hết', 'calm symbolic illustration of a protective amber shield aura around a human silhouette in shadow'),
            ('stay_calm_memorize', 'Giữ bình tĩnh và ghi nhớ đặc điểm nhận dạng cung cấp cho công an', 'clean investigative silhouette motif, magnifying glass over footprints and clothing outline, no text'),
            ('community_watch_network', 'Sự cảnh giác chủ động của cộng đồng tạo lá chắn vững chắc', 'wide shot of a brightly lit neighborhood street at dusk, warm windows and connected amber light lines'),
            ('scales_of_justice_light', 'Lưới trời lồng lộng không bao giờ bỏ lọt kẻ thủ ác', 'symbolic brass scales of justice silhouette balanced against a warm amber sunset sky'),
            ('amber_eyes_outro_city', 'Đường chân trời đô thị bình yên dưới ánh đèn vàng ấm áp', 'symbolic closing shot of a city skyline at twilight with warm amber lights glowing across safe neighborhoods'),
            ('amber_eyes_end_card', 'Khung kết thúc Amber Eyes dành chỗ cho thẻ video tiếp theo', 'minimalist dark slate-blue and warm amber abstract noir background with subtle vignette, clean space for end cards'),
        ]
    }
}

jobs = []
md_lines = [
    '# BỘ PROMPT SINH ẢNH NỀN 16:9 — TẬP 64: HỒ SƠ CHU KHẮC HOA (160 ẢNH)',
    '',
    '- **Kịch bản áp dụng:** `01_KICH_BAN/Ho_So_Toi_Pham/Tap64/kichban_tap64_22112026.md` (235 câu thoại, 5 Hồi)',
    '- **Tổng số lượng:** **160 ảnh** (32 ảnh/hồi × 5 hồi)',
    '- **Phong cách bắt buộc:** Graphic novel noir, 16:9 widescreen, high contrast ink and cel-shaded shadows, moody amber and cold slate-blue lighting, **human figures strictly as dark silhouettes with no visible facial features**, **no text, no letters, no numbers, no watermarks**.',
    ''
]

style_prefix = 'Graphic novel noir illustration, 16:9 widescreen, high contrast ink shadows, moody amber and cold slate-blue lighting, '
style_suffix = ', human figures strictly as dark silhouettes with no visible facial features, no text, no letters, no numbers, no watermarks.'

for act_num, data in acts.items():
    md_lines.append('---')
    md_lines.append('')
    md_lines.append(f'## {data["title"]}')
    md_lines.append('')
    idx = 1
    for slug, desc, base_prompt in data['scenes']:
        name1 = f't64_a{act_num}_{idx:02d}_{slug}_wide'
        desc1 = f'{desc} (toàn cảnh).'
        prompt1 = style_prefix + 'wide establishing shot, ' + base_prompt + style_suffix
        jobs.append({'name': name1, 'act': act_num, 'sentences': f'{act_num}.01', 'desc': desc1, 'prompt': prompt1})
        md_lines.append(f'{idx}. **`{name1}`**')
        md_lines.append(f'   - *Cảnh:* {desc1}')
        md_lines.append(f'   - *Prompt:* `{prompt1}`')
        md_lines.append('')
        idx += 1

        name2 = f't64_a{act_num}_{idx:02d}_{slug}_detail'
        desc2 = f'{desc} (cận cảnh / góc nghiêng kịch tính).'
        prompt2 = style_prefix + 'dramatic low-angle close-up, ' + base_prompt + style_suffix
        jobs.append({'name': name2, 'act': act_num, 'sentences': f'{act_num}.01', 'desc': desc2, 'prompt': prompt2})
        md_lines.append(f'{idx}. **`{name2}`**')
        md_lines.append(f'   - *Cảnh:* {desc2}')
        md_lines.append(f'   - *Prompt:* `{prompt2}`')
        md_lines.append('')
        idx += 1

with open('02_SAN_XUAT/Ho_So_Toi_Pham/Tap64/Prompt_Sinh_Anh_Tap64.md', 'w', encoding='utf-8') as f:
    f.write('\n'.join(md_lines))

with open('.work/bg_jobs_tap64.json', 'w', encoding='utf-8') as f:
    json.dump(jobs, f, ensure_ascii=False, indent=2)

print('Tổng số prompt & jobs đã tạo:', len(jobs))
