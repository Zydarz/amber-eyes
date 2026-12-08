from pathlib import Path

def lines_of(txt):
    return [x.strip() for x in txt.strip().splitlines() if x.strip()]

def block(role, direction, txt):
    ss = lines_of(txt)
    return '\n\n**{}** *({})*:\n'.format(role, direction) + '\n'.join(ss) + '\n', len(ss)

insertions = {
4: [
('HOST','Bổ sung hồ sơ điều tra công khai và lỗ hổng giám sát thể chế','''
Để hiểu trọn vẹn sức mạnh của hào quang thể chế, chúng ta cần nhìn vào chính kết luận điều tra công khai sau án mạng.
Báo cáo đầu tiên của Ủy ban Điều tra Shipman do Thẩm phán Janet Smith chủ trì đã xác định hai trăm mười lăm bệnh nhân bị Harold Shipman sát hại.
Ủy ban cũng ghi nhận nghi ngờ thực sự đối với bốn mươi lăm trường hợp tử vong khác.
Trong tổng số hai trăm mười lăm nạn nhân được xác nhận, có một trăm bảy mươi mốt phụ nữ và bốn mươi bốn nam giới.
Ủy ban đã xem xét tổng cộng tám trăm tám mươi tám ca tử vong để đi đến kết luận đó.
Con số khổng lồ ấy không phải kết quả của một sai sót duy nhất, mà là sản phẩm của một hệ thống tin tưởng mù quáng trong nhiều thập kỷ.
'''),
('ĐIỀU TRA VIÊN','Phân tích các điểm mù nghiệp vụ trong vụ Shipman','''
Theo tóm tắt báo cáo điều tra của BBC, ba nạn nhân cuối cùng của Shipman có thể đã được cứu nếu cuộc điều tra của cảnh sát vào tháng ba năm 1998 được thực hiện đúng nghiệp vụ.
Hai điều tra viên phụ trách giai đoạn đó bị đánh giá là thiếu kinh nghiệm và không phù hợp để xử lý một hồ sơ phức tạp như vậy.
Họ đã bỏ qua nhiều cơ hội phát hiện sự bất thường trong chứng tử, đơn thuốc và chữ ký liên quan đến hỏa táng.
Chính vì vậy, thảm kịch không chỉ nằm ở tội ác của một cá nhân, mà còn nằm ở cách các cơ quan bảo vệ công chúng tự làm tê liệt chính mình.
Ở bước ngoặt cuối cùng, di chúc giả mạo của nạn nhân Kathleen Grundy đã trở thành sơ hở khiến Shipman bị phanh phui.
Báo cáo điều tra nhận định việc làm giả di chúc ấy quá thô thiển đến mức gần như khiến việc bị phát hiện trở nên không thể tránh khỏi.
Thẩm phán Janet Smith thậm chí gợi ý rằng Shipman có thể đã bị thúc đẩy bởi nhu cầu thu hút sự chú ý vào chính mình và tội ác của hắn.
Tuy nhiên, đó vẫn chỉ là suy luận điều tra, không phải lời thú nhận hay chẩn đoán tâm thần chính thức.
Shipman vẫn tiếp tục tuyên bố vô tội và từ chối trải qua các đánh giá tâm thần mà các nhà điều tra mong muốn.
Điều đó khiến động cơ sâu xa của hắn mãi mãi nằm trong vùng bí ẩn, nhưng không làm giảm trách nhiệm pháp lý hay hậu quả của hành vi.
'''),
('CHUYÊN GIA TÂM LÝ','Giải mã cách lòng tin chuyên môn biến thành điểm mù thể chế','''
Vụ Shipman cho thấy hào quang nghề nghiệp không chỉ tồn tại trong tâm trí bệnh nhân, mà còn len vào tâm trí cảnh sát, dược sĩ, đồng nghiệp và cơ quan quản lý.
Khi một người mang danh bác sĩ gia đình lâu năm, các dấu hiệu bất thường dễ bị diễn giải thành sự trùng hợp đáng thương thay vì bằng chứng cần kiểm tra.
Đây là cơ chế giảm tải nhận thức của một hệ thống quá tải: tin vào chuyên gia thì ít tốn năng lượng hơn là nghi ngờ chuyên gia.
Nhưng niềm tin thể chế chỉ có giá trị khi đi cùng khả năng kiểm chứng độc lập.
Một bác sĩ giỏi vẫn cần bị kiểm tra; một cơ quan uy tín vẫn cần chịu giám sát; một kết luận y khoa vẫn cần hồ sơ minh bạch.
Khi sự tôn kính biến thành miễn trừ khỏi nghi vấn, uy tín nghề nghiệp vô tình trở thành vũ khí bảo vệ kẻ sai phạm.
Đây chính là điểm mù xã hội nguy hiểm nhất của hào quang thể chế.
Nó không khiến người ta ngu ngốc, mà khiến người ta chủ động tránh nhìn vào điều có thể phá vỡ cảm giác an toàn.
Và trong y khoa, cái giá của việc né tránh đó có thể là sinh mạng con người.
'''),
('ĐIỀU TRA VIÊN','Bổ sung hồ sơ Michael Swango và cơ chế chuyển vùng né tránh giám sát','''
Vụ Michael Swango cũng cho thấy một dạng điểm mù khác: kẻ sai phạm liên tục di chuyển giữa các bệnh viện, các bang và thậm chí các quốc gia để vượt khỏi tầm kiểm soát.
Năm 1985, Swango từng bị kết án vì đầu độc đồng nghiệp và nhận mức án năm năm tù, nhưng sau đó vẫn tìm được đường quay lại môi trường y tế.
Khi bị phát hiện, hắn không đối diện trực tiếp với trách nhiệm mà thay tên, đổi nơi làm việc và tiếp tục lợi dụng kẽ hở tuyển dụng.
Đến năm 2000, trong thỏa thuận nhận tội để tránh án tử hình, hắn thừa nhận sát hại ba bệnh nhân tại một bệnh viện cựu chiến binh ở New York.
Bản án cuối cùng là ba án tù chung thân liên tiếp không được ân xá, cùng một bản án khác ở Ohio.
Một số tài liệu y khoa ước tính số nạn nhân có thể lên tới sáu mươi người, nhưng con số được chứng minh trước tòa thấp hơn nhiều và cần được trình bày thận trọng.
Đây là điểm cốt lõi của phân tích tội phạm học: ta không cần thổi phồng con số để nhận ra mức độ nguy hiểm của một hệ thống cho phép kẻ sai phạm tái xuất hiện nhiều lần.
''')],
14: [
('HOST','Bổ sung hậu quả văn hóa và tài chính thực tế','''
Hai vụ án này cũng cho thấy thiệt hại không chỉ nằm ở giá trị vật chất bị lấy đi.
Nó còn nằm ở sự phá vỡ niềm tin vào bảo tàng, ngân hàng, hệ thống thanh toán và cả ý nghĩa công bằng trong đời sống thường nhật.
Một bảo tàng mất tác phẩm không chỉ mất tài sản, mà còn mất khả năng chia sẻ di sản chung với công chúng.
Một khách hàng bị đánh cắp dữ liệu thẻ không chỉ mất tiền, mà còn phải sống trong lo âu bị mạo danh nhiều năm sau đó.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện pháp lý vụ Breitwieser','''
Theo hồ sơ báo chí Pháp và quốc tế, Stephane Breitwieser thừa nhận đánh cắp hai trăm ba mươi chín tác phẩm từ một trăm bảy mươi hai bảo tàng trên khắp châu Âu.
Tại phiên tòa Strasbourg năm 2005, hắn bị tuyên hai mươi sáu tháng tù, còn mẹ hắn bị tuyên mười tám tháng tù vì phá hủy nhiều tác phẩm để che giấu tang vật.
Bạn gái cũ của hắn, người đứng cảnh giới trong một số vụ trộm, cũng nhận án tù.
Cảnh sát sau đó trục vớt được khoảng một trăm hiện vật từ kênh Rhône–Rhine, nhưng nhiều tác phẩm quý đã bị phá hủy hoàn toàn.
Có những bức tranh không bao giờ được tìm lại, trong đó sự mất mát không thể quy đổi đơn giản thành tiền bạc.
Đây chính là điểm làm sụp đổ luận điệu không làm ai bị thương: thiệt hại văn hóa có thể là vĩnh viễn, ngay cả khi không có ai bị tổn thương thể xác.
Kẻ trộm không cứu rỗi nghệ thuật; hắn tước đoạt quyền được chiêm ngưỡng nghệ thuật của cả một cộng đồng.
'''),
('CHUYÊN GIA TÂM LÝ','Phân tích cách não biến thiệt hại trừu tượng thành không có thật','''
Phủ nhận thiệt hại hoạt động mạnh nhất khi nạn nhân không đứng trước mặt kẻ gây hại.
Một bức tranh bị lấy khỏi bảo tàng không phát ra tiếng kêu đau; một tài khoản ngân hàng bị rút cạn không xuất hiện như một khuôn mặt đang khóc.
Vì thế, bộ não của kẻ phạm tội dễ gom toàn bộ hậu quả vào một danh mục trừu tượng gọi là thiệt hại vật chất.
Nhưng thiệt hại tâm lý không cần máu mới tồn tại.
Cảm giác bị xâm phạm, sự mất an toàn, nỗi lo bị mạo danh và gánh nặng khôi phục cuộc sống đều là những tổn thương có thật.
Kẻ phạm tội chỉ không nhìn thấy chúng vì hắn cố tình không nhìn.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện pháp lý vụ Albert Gonzalez','''
Trong vụ Albert Gonzalez, cơ quan công tố Mỹ cáo buộc nhóm của hắn đánh cắp dữ liệu hơn một trăm bảy mươi triệu thẻ tín dụng và thẻ ghi nợ.
Theo bản tin Associated Press năm 2009, Gonzalez đồng ý nhận tội trong thỏa thuận có thể đưa hắn vào tù từ mười lăm đến hai mươi lăm năm.
Hắn phải tịch thu máy tính, căn hộ, xe hơi và tiền mặt, trong đó có khoảng một phẩy một triệu đô la bị chôn tại sân sau nhà cha mẹ.
Tháng 3 năm 2010, hắn bị tuyên hai mươi năm tù liên bang, một trong những bản án nặng nhất thời điểm đó đối với tội phạm mạng.
Những con số này cho thấy pháp luật không đánh giá tội ác kỹ thuật số chỉ bằng thương tích vật lý.
Khi dữ liệu và tiền bạc của hàng triệu người bị xâm phạm, thiệt hại xã hội hoàn toàn là hiện thực pháp lý.
''')],
18: [
('HOST','Bổ sung nền tảng pháp lý quốc tế của trách nhiệm cá nhân','''
Để hiểu vì sao luận điệu phục tùng sụp đổ, cần nhìn lại nguyên tắc được củng cố sau Thế chiến thứ hai.
Luật của Tòa án Quân sự Quốc tế Nuremberg khẳng định việc làm theo mệnh lệnh cấp trên không tự động xóa bỏ trách nhiệm hình sự.
Nguyên tắc then chốt là con người vẫn phải chịu trách nhiệm khi trên thực tế họ có khả năng lựa chọn đạo đức.
Một mệnh lệnh hiển nhiên phi pháp không thể biến hành vi tàn ác thành nghĩa vụ chính đáng.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện vụ Eichmann và giới hạn của biện hộ cấp trên','''
Tại Jerusalem, Eichmann khai rằng lời thề trung thành và hệ thống cấp bậc buộc hắn phải thi hành nhiệm vụ.
Tuy nhiên, tòa án nhận thấy hắn không chỉ thụ động vâng lệnh, mà còn chủ động tổ chức, điều phối và thúc đẩy cỗ máy hủy diệt.
Các tài liệu pháp lý về phiên tòa nhấn mạnh rằng hắn đã vượt xa vai trò của một công chức bị động trong nhiều tình huống.
Điều này làm sụp đổ bức hình tự vẽ về một chiếc bánh răng không có ý chí.
Eichmann bị kết án tử hình tại Israel và bị hành quyết năm 1962 sau khi Tòa án Tối cao giữ nguyên phán quyết.
Bản án không trừng phạt một chiếc bánh răng máy móc; bản án trừng phạt một con người đã lựa chọn phục vụ cái ác trong nhiều năm.
Đó là ranh giới pháp lý quan trọng giữa áp lực thật và sự đồng lõa tự nguyện.
'''),
('CHUYÊN GIA TÂM LÝ','Giải thích vì sao con người vẫn giữ được khả năng lựa chọn đạo đức','''
Tâm lý học không phủ nhận áp lực phục tùng là có thật.
Thí nghiệm của Milgram cho thấy con người có thể đi rất xa khi một quyền lực hợp pháp liên tục thúc ép họ.
Nhưng cùng một thí nghiệm cũng cho thấy vẫn có những người dừng lại, phản đối hoặc rời khỏi tình huống.
Chính sự khác biệt đó chứng minh trách nhiệm cá nhân không biến mất hoàn toàn trước mệnh lệnh.
Áp lực có thể giải thích hành vi, nhưng không tự động biện minh cho hành vi.
Khi mệnh lệnh yêu cầu tước đoạt nhân tính của người khác, ngưỡng đạo đức bắt buộc cá nhân phải dừng lại.
Sự dũng cảm đạo đức không phải lúc nào cũng là hành động anh hùng lớn lao; đôi khi nó chỉ là từ chối bấm nút, từ chối ký lệnh, hoặc từ chối im lặng.
Nhưng chính những từ chối nhỏ ấy là điểm mà nhân tính vẫn còn tồn tại trong cỗ máy bạo lực.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện vụ Calley và ý nghĩa của mệnh lệnh bất hợp pháp','''
Trong vụ William Calley, Tòa án Kháng cáo Quân sự Hoa Kỳ xác nhận hắn bị kết tội sát hại có chủ đích hai mươi hai thường dân không chống cự tại Mỹ Lai.
Bản án ban đầu là tù chung thân, sau đó được giảm xuống hai mươi năm lao động khổ sai và tiếp tục bị giảm trong quá trình xem xét.
Điểm quan trọng là tòa án quân sự khẳng định một mệnh lệnh giết người không chống cự, nếu tồn tại, vẫn là mệnh lệnh phi pháp.
Một người lính không được phép dùng kỷ luật quân đội để tắt đi phán đoán đạo đức căn bản.
Trách nhiệm của cấp trên không xóa trách nhiệm của người trực tiếp thực hiện.
''')],
19: [
('HOST','Bổ sung bối cảnh tư liệu và giới hạn của lời tự thuộc','''
Với Carl Panzram, chúng ta phải đối diện với một vấn đề đặc biệt của tội phạm học: lời khai tự viết có thể vừa là bằng chứng quý giá, vừa là sân khấu phô trương.
Panzram tự nhận sát hại hai mươi mốt người, nhưng các nhà nghiên cứu chỉ xác nhận được một số ít trong số đó.
Điều đáng phân tích không phải là biến hắn thành huyền thoại tội ác, mà là hiểu cách hắn dùng lời kể để xây dựng hình ảnh một kẻ thù ghét toàn bộ nhân loại.
Bản thảo tự truyện và thư từ của hắn hiện được lưu giữ trong bộ sưu tập Carl Panzram Papers tại Đại học Bang San Diego.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện pháp lý vụ Panzram','''
Theo hồ sơ lưu trữ, Panzram bị kết án tử hình vì sát hại Robert Warnke, một quản giáo tại Nhà tù Leavenworth.
Hắn bị treo cổ vào ngày 5 tháng 9 năm 1930.
Trong tự truyện, hắn nhiều lần đổ lỗi cho trại cải tạo, nhà tù và xã hội vì đã dạy hắn sống bằng bạo lực.
Tuy nhiên, việc một người từng bị đối xử tàn tệ không thể biến việc người đó sát hại người khác thành hành vi chính đáng.
Pháp luật có thể xem xét bối cảnh gây nên tội ác, nhưng không cho phép dùng bối cảnh đó để xóa trách nhiệm cá nhân.
Đây là điểm mà cơ chế so sánh có lợi thường cố tình làm mờ.
Nó biến một câu chuyện cần được hiểu thành một chiếc khiên để tránh bị phán xét.
Hiểu nguồn cơn bạo lực là việc của khoa học; miễn tội cho bạo lực không phải là hệ quả tất yếu của sự hiểu biết đó.
'''),
('CHUYÊN GIA TÂM LÝ','Phân tích cơ chế tương đối hóa cái ác trong tâm trí Panzram','''
Trong tâm trí Panzram, chiến tranh, thực dân và nhà tù trở thành những cái ác lớn hơn mà hắn dùng để thu nhỏ tội lỗi của chính mình.
Đây là thao tác so sánh có lợi điển hình: chọn một thước đo khổng lồ để hành vi cá nhân trông nhỏ bé.
Nhưng phép so sánh ấy sai ngay từ điểm xuất phát vì nó trộn lẫn trách nhiệm tập thể, trách nhiệm chính trị và trách nhiệm hình sự cá nhân.
Một hệ thống tàn bạo không làm cho một hành vi giết người cụ thể trở nên nhân đạo hơn.
Cũng không có nạn nhân nào được hồi sinh vì kẻ giết họ chỉ ra rằng thế giới còn nhiều kẻ xấu khác.
Trong tâm lý học nhận thức, đây là cách bộ não bảo vệ hình ảnh bản ngã bằng cách thay đổi thước đo thay vì thay đổi hành vi.
Kẻ phạm tội không cần trở thành người tốt; hắn chỉ cần tìm được một người mà hắn cho là tệ hơn mình.
Và một khi thước đo đạo đức bị kéo xuống đáy của xã hội, gần như bất kỳ tội ác nào cũng có thể tự xưng là chưa đến mức tồi tệ nhất.
'''),
('ĐIỀU TRA VIÊN','Bổ sung dữ kiện pháp lý vụ Charles Sobhraj','''
Với Charles Sobhraj, Reuters ghi nhận cảnh sát nhiều quốc gia cho rằng hắn liên quan đến cái chết của hơn hai mươi khách du lịch ba lô trẻ trên khắp châu Á trong thập niên 1970 và 1980.
Tuy nhiên, số vụ được chứng minh bằng bản án cụ thể ít hơn nhiều so với những nghi ngờ truyền thông.
Sobhraj từng bị kết án tại Ấn Độ, trốn tù rồi bị bắt lại và được trả tự do năm 1997.
Năm 2003, hắn bị bắt tại Nepal và sau đó bị các tòa án Nepal kết án chung thân trong những vụ giết người khách du lịch.
Tháng 12 năm 2022, Tòa án Tối cao Nepal ra lệnh trả tự do cho hắn vì tuổi cao và tình trạng sức khỏe sau khi hắn đã ngồi tù mười chín năm.
Việc được trả tự do vì lý do nhân đạo hay tuổi tác không làm thay đổi bản chất các phán quyết trước đó.
Nó cũng không biến những lời tự biện hộ chính trị của hắn thành sự thật.
'''),
('CHUYÊN GIA TÂM LÝ','Đúc kết giới hạn của mọi phép so sánh đạo đức','''
Bài học cuối cùng là đạo đức không vận hành theo kiểu bảng xếp hạng tội ác.
Một hành vi sai không trở nên đúng chỉ vì tồn tại một hành vi sai khác lớn hơn.
Khi chúng ta so sánh mình với kẻ tệ nhất, chúng ta đã vô thức từ bỏ trách nhiệm trở thành người tốt hơn.
Sự liêm chính bắt đầu từ việc đối diện hành vi của chính mình, không cần thước đo bằng tội lỗi của người khác.
''')]
}

base=Path('01_KICH_BAN/BayTamLyVaHanhVi')
expected={4:32,14:23,18:24,19:31}
for ep,parts in insertions.items():
    if ep != 19:
        continue
    p=next(base.rglob(f'kichban_tap{ep:02d}.md'))
    text=p.read_text(encoding='utf-8')
    total=sum(lines_of(txt).__len__() for _,_,txt in parts)
    if total != expected[ep]:
        raise SystemExit(f'EP{ep}: expected {expected[ep]} got {total}')
    add=''.join(block(role,direction,txt)[0] for role,direction,txt in parts)
    h5=text.index('## HỒI 5')
    cut=text.rfind('\n---',0,h5)
    if cut<0: raise SystemExit(f'EP{ep}: no insertion point')
    text=text[:cut]+'\n'+add+'\n---'+text[cut+len('\n---'):]
    p.write_text(text,encoding='utf-8',newline='')
    print('inserted',ep,total,p)
