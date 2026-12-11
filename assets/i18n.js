// Open Palms: English / Tiếng Việt switch.
// Swaps every visible string (and placeholders, alt text, labels, page titles) for its Vietnamese version.
// The choice is remembered on this device; ?lang=vi or ?lang=en in the address also works.
(function () {
  var VI = {
    "Open Palms Festival | Da Nang, Vietnam": "Lễ hội Open Palms | Đà Nẵng, Việt Nam",
    "Sections": "Các mục",
    "What it is": "Lễ hội là gì",
    "The weekend": "Ba ngày lễ hội",
    "The grounds": "Khu lễ hội",
    "Unity Pavilion": "Nhà Đoàn Kết",
    "Where it goes": "Hành trình",
    "Vendors": "Gian hàng",
    "Be first to know": "Nhận tin sớm nhất",
    "Menu": "Menu",
    "Sections menu": "Menu các mục",
    "What we believe": "Điều chúng tôi tin",
    "Get involved": "Tham gia",
    "Open Palms Music Festival Da Nang. A collage of palm trees, a festival crowd and an open upturned hand.": "Lễ hội âm nhạc Open Palms Đà Nẵng. Ảnh ghép hàng dừa, đám đông lễ hội và một bàn tay mở ngửa.",
    "The Global Music Festival For World Peace": "Lễ hội âm nhạc toàn cầu vì hòa bình thế giới",
    "The global music festival for world peace.": "Lễ hội âm nhạc toàn cầu vì hòa bình thế giới.",
    "Three days": "Ba ngày",
    "One beach": "Một bãi biển",
    "Da Nang, Vietnam": "Đà Nẵng, Việt Nam",
    "The invitation": "Lời mời",
    "Be first to know.": "Nhận tin sớm nhất.",
    "Dates, artists and tickets are still to come. Leave your name, email and home city, and you’ll hear before anyone else.": "Ngày diễn ra, nghệ sĩ và vé sẽ sớm được công bố. Hãy để lại tên, email và thành phố của bạn để nhận tin trước tất cả mọi người.",
    "Name": "Tên",
    "Your name": "Tên của bạn",
    "Email": "Email",
    "you@example.com": "ban@example.com",
    "Home city": "Thành phố",
    "Da Nang": "Đà Nẵng",
    "Keep me posted": "Báo tin cho tôi",
    "A real festival first. The peace is in who stands next to you.": "Trước hết là một lễ hội thật sự. Hòa bình nằm ở người đứng cạnh bạn.",
    "Big artists, one stage, thousands of people.": "Nghệ sĩ lớn, một sân khấu, hàng nghìn người.",
    "People come for the music.": "Mọi người đến vì âm nhạc.",
    "The peace is in who ends up standing next to you.": "Hòa bình nằm ở người đứng cạnh bạn.",
    "Collage of a raised open hand, a festival crowd and speaker stacks.": "Ảnh ghép một bàn tay mở giơ cao, đám đông lễ hội và dàn loa.",
    "Five postage stamps side by side: a Buddha, the Om symbol, a cross, a crescent and star, and a Star of David.": "Năm con tem đặt cạnh nhau: tượng Phật, biểu tượng Om, thánh giá, trăng lưỡi liềm và ngôi sao, và Ngôi sao David.",
    "We’re not the same. We can still love each other. Through music.": "Chúng ta không giống nhau. Nhưng vẫn có thể yêu thương nhau. Qua âm nhạc.",
    "Nobody is asked to blend, convert or agree.": "Không ai bị yêu cầu hòa lẫn, cải đạo hay đồng ý.",
    "Each culture stays fully itself.": "Mỗi nền văn hóa vẫn trọn vẹn là chính mình.",
    "Peace is something you do together.": "Hòa bình là điều chúng ta cùng nhau làm.",
    "Why it exists": "Vì sao có lễ hội này",
    "Cultures make the news when people fight. We want to show the other side.": "Các nền văn hóa lên bản tin khi người ta xung đột. Chúng tôi muốn cho thấy mặt còn lại.",
    "Music is one of the few things every culture already shares.": "Âm nhạc là một trong số ít điều mà mọi nền văn hóa đều có chung.",
    "A weekend that shows peace instead of talking about it.": "Một dịp cuối tuần thể hiện hòa bình thay vì chỉ nói về nó.",
    "Something people can stand inside, film and carry home.": "Một điều mọi người có thể đứng giữa, quay lại và mang về nhà.",
    "Three days. One beach. Da Nang.": "Ba ngày. Một bãi biển. Đà Nẵng.",
    "Three days of music on the beach in Da Nang, Vietnam.": "Ba ngày âm nhạc trên bãi biển Đà Nẵng, Việt Nam.",
    "Vietnamese artists alongside international acts.": "Nghệ sĩ Việt Nam cùng nghệ sĩ quốc tế.",
    "It starts with the cultures that live here, side by side.": "Bắt đầu từ những nền văn hóa ngay tại đây, cùng bên nhau.",
    "Open to everyone, whatever your background.": "Chào đón tất cả mọi người, dù bạn đến từ đâu.",
    "Collage of a beach at dusk, palm trees, and a festival stage on the sand with boats in the water.": "Ảnh ghép bãi biển lúc hoàng hôn, hàng dừa và sân khấu lễ hội trên cát với thuyền trên mặt nước.",
    "One path from the gate to the sea.": "Một lối đi từ cổng ra biển.",
    "Walk in from the road, top up your wristband, and follow one wide path. The stage, the bars, the food and the Unity Pavilion all branch off it.": "Đi vào từ đường lớn, nạp tiền vào vòng tay và theo một lối đi rộng. Sân khấu, quầy bar, khu ẩm thực và Nhà Đoàn Kết đều rẽ ra từ lối này.",
    "Concept map of the festival grounds: entrance and wristbands, welcome plaza, main stage and crowd field, bars, food market, second stage on the beach, and the Unity Pavilion in a quiet garden.": "Bản đồ phác thảo khu lễ hội: lối vào và quầy vòng tay, quảng trường chào đón, sân khấu chính và khu khán giả, quầy bar, chợ ẩm thực, sân khấu thứ hai trên bãi biển, và Nhà Đoàn Kết trong khu vườn yên tĩnh.",
    "Concept sketch, not to scale. No venue is chosen yet. Select the map to open it full size.": "Bản phác thảo, không theo tỷ lệ. Chưa chọn địa điểm. Chạm vào bản đồ để xem cỡ lớn.",
    "One pavilion. Everyone facing their own way.": "Một mái nhà. Mỗi người hướng về phía của mình.",
    "A shared prayer space on the grounds, open all weekend.": "Một không gian cầu nguyện chung trong khu lễ hội, mở cửa suốt ba ngày.",
    "Set in a quiet garden, away from both stages.": "Nằm trong khu vườn yên tĩnh, cách xa cả hai sân khấu.",
    "Designed with advice from each faith it serves.": "Được thiết kế với sự góp ý của từng đức tin mà nơi này phục vụ.",
    "The Multi Culture Pavilion": "Nhà Đa Văn Hóa",
    "The Unity Pavilion": "Nhà Đoàn Kết",
    "Every culture. Its own space. One roof.": "Mỗi nền văn hóa. Một không gian riêng. Chung một mái nhà.",
    "Every culture has a place here.": "Mọi nền văn hóa đều có chỗ ở đây.",
    "Celebrate, reflect or simply rest the way your culture does. Nothing blended, but still together.": "Chung vui, suy ngẫm hay đơn giản là nghỉ ngơi theo cách của nền văn hóa bạn. Không pha trộn, nhưng vẫn ở bên nhau.",
    "Set in a quiet space away from both stages, open all weekend.": "Nằm ở một khu yên tĩnh, cách xa cả hai sân khấu, mở cửa suốt cuối tuần.",
    "Layout of the Unity Pavilion: prayer mats facing Mecca, chairs facing Jerusalem, an open center, and curtained bays for the Buddha statue, the Hindu statue and the cross.": "Sơ đồ Nhà Đoàn Kết: thảm cầu nguyện hướng về Mecca, ghế hướng về Jerusalem, khoảng giữa để trống, và các gian có rèm cho tượng Phật, tượng Hindu và thánh giá.",
    "Layout of the shared Unity Pavilion: prayer mats facing Mecca, chairs facing Jerusalem, an open center, and curtained bays for the Buddha statue, the Hindu statue and the cross.": "Sơ đồ Nhà Đoàn Kết: thảm cầu nguyện hướng về Mecca, ghế hướng về Jerusalem, khoảng giữa để trống, và các gian có rèm cho tượng Phật, tượng Hindu và thánh giá.",
    "Draft layout. Details are being checked with advisers from each community.": "Sơ đồ nháp. Các chi tiết đang được kiểm tra cùng cố vấn của từng cộng đồng.",
    "Where it goes: Da Nang, Abu Dhabi, the Holy Land": "Hành trình: Đà Nẵng, Abu Dhabi, Đất Thánh",
    "Where it goes: Da Nang, Abu Dhabi, the Holy Land. Three torn panels of a tropical beach, a desert skyline and old stone hills, with one open hand reaching across all three.": "Hành trình: Đà Nẵng, Abu Dhabi, Đất Thánh. Ba mảnh giấy xé: bãi biển nhiệt đới, đường chân trời sa mạc và những ngọn đồi đá cổ, với một bàn tay mở vươn qua cả ba.",
    "It starts in Da Nang.": "Bắt đầu từ Đà Nẵng.",
    "Each stop adds the cultures of that place.": "Mỗi điểm dừng thêm vào những nền văn hóa của nơi đó.",
    "It builds toward the Holy Land.": "Hướng tới Đất Thánh.",
    "Where every culture stands on the same ground.": "Nơi mọi nền văn hóa cùng đứng trên một mảnh đất.",
    "The open hand stays the same.": "Bàn tay mở vẫn luôn như vậy.",
    "Each city brings its own culture and artists.": "Mỗi thành phố mang đến văn hóa và nghệ sĩ của riêng mình.",
    "The rest gets built together.": "Phần còn lại, chúng ta cùng nhau xây dựng.",
    "Artists": "Nghệ sĩ",
    "Play the first one. Any genre, any background.": "Biểu diễn ở mùa đầu tiên. Mọi thể loại, mọi xuất thân.",
    "I want to play": "Tôi muốn biểu diễn",
    "Sponsors": "Nhà tài trợ",
    "Put your name behind a weekend that shows peace.": "Đồng hành cùng một dịp cuối tuần thể hiện hòa bình.",
    "I want to back it": "Tôi muốn tài trợ",
    "Volunteers": "Tình nguyện viên",
    "Help run the gate, the grounds and the Unity Pavilion.": "Hỗ trợ ở cổng, trong khu lễ hội và tại Nhà Đoàn Kết.",
    "I want to help": "Tôi muốn giúp",
    "Sell at Open Palms.": "Mở gian hàng tại Open Palms.",
    "We’re building a market by the sea, with local food, drink and makers from Da Nang and beyond. Three days, thousands of people, one beach.": "Chúng tôi đang xây dựng một khu chợ bên biển với đồ ăn, thức uống và sản phẩm thủ công từ Đà Nẵng và khắp nơi. Ba ngày, hàng nghìn người, một bãi biển.",
    "Food and drink": "Đồ ăn và thức uống",
    "Street food, local favourites, coffee, smoothies, coconuts and dessert. Vegetarian, halal and kosher options especially welcome.": "Đồ ăn đường phố, món địa phương, cà phê, sinh tố, dừa và tráng miệng. Đặc biệt chào đón các lựa chọn chay, halal và kosher.",
    "Makers and merch": "Đồ thủ công và vật phẩm",
    "Local crafts, clothing, art, prints and beach gear from independent makers.": "Đồ thủ công địa phương, quần áo, tranh, ấn phẩm và đồ đi biển từ các nhà sản xuất độc lập.",
    "How it works": "Cách thức hoạt động",
    "The festival is cashless. Guests pay with their wristband.": "Lễ hội không dùng tiền mặt. Khách thanh toán bằng vòng tay.",
    "Stalls sit in the market and by each stage.": "Các gian hàng nằm trong khu chợ và cạnh mỗi sân khấu.",
    "Stall fees, power and setup details come in the vendor pack.": "Phí gian hàng, điện và chi tiết lắp đặt có trong bộ tài liệu dành cho gian hàng.",
    "Stall fees, power and setup details are in the": "Phí gian hàng, điện và chi tiết lắp đặt có trong",
    "vendor pack": "cẩm nang gian hàng",
    "Apply to be a vendor": "Đăng ký mở gian hàng",
    "Business name": "Tên cơ sở kinh doanh",
    "What you sell": "Bạn bán gì",
    "Choose one": "Chọn một",
    "Other": "Khác",
    "Page name or link": "Tên trang hoặc đường dẫn",
    "Your following helps us choose vendors and spread the word.": "Lượng người theo dõi giúp chúng tôi chọn gian hàng và lan tỏa lễ hội.",
    "Website": "Website",
    "yourshop.com": "cuahangcuaban.com",
    "Instagram or website": "Instagram hoặc website",
    "@yourshop": "@cuahangcuaban",
    "Tell us more": "Kể thêm cho chúng tôi",
    "What you sell, your price range, and anything you need for your stall.": "Bạn bán gì, khoảng giá, và những gì bạn cần cho gian hàng.",
    "Send application": "Gửi đăng ký",
    "We’ll reply with the vendor pack: stall fees, power and setup.": "Chúng tôi sẽ gửi bộ tài liệu gian hàng: phí, điện và lắp đặt.",
    "Come with open palms.": "Hãy đến với bàn tay rộng mở.",
    "The invitation: Come with open palms. Yellow paper with a turquoise palm tree and a pink festival crowd.": "Lời mời: Hãy đến với bàn tay rộng mở. Giấy vàng với cây dừa màu ngọc lam và đám đông lễ hội màu hồng.",
    "This is the vision. The rest gets built together.": "Đây là tầm nhìn. Phần còn lại, chúng ta cùng nhau xây dựng.",
    "Save the season": "Hãy dành thời gian",
    "Summer 2027": "Mùa hè 2027",
    "Contact:": "Liên hệ:",
    "Open Palms on Instagram": "Open Palms trên Instagram",
    "Open Palms on TikTok": "Open Palms trên TikTok",
    "Open Palms on Facebook": "Open Palms trên Facebook",
    "Full-size image": "Ảnh cỡ lớn",
    "Close": "Đóng",
    "Artists | Open Palms Festival": "Nghệ sĩ | Lễ hội Open Palms",
    "Open Palms, back to home": "Open Palms, về trang chủ",
    "← Back": "← Quay lại",
    "to the site": "trang chủ",
    "Play Open Palms.": "Biểu diễn tại Open Palms.",
    "Any genre, any faith, or none. We’re looking for artists who want to make the case for peace with a stage, a crowd and three days on the beach in Da Nang.": "Mọi thể loại, mọi đức tin, hoặc không theo đức tin nào. Chúng tôi tìm những nghệ sĩ muốn lên tiếng cho hòa bình với một sân khấu, một đám đông và ba ngày trên bãi biển Đà Nẵng.",
    "Watch your Instagram.": "Hãy để ý Instagram của bạn.",
    "We reach out to artists by Instagram DM. If you want to play, keep an eye on your DMs and message requests, and make sure the handle below is right.": "Chúng tôi liên hệ nghệ sĩ qua tin nhắn Instagram. Nếu bạn muốn biểu diễn, hãy để ý hộp thư và mục tin nhắn chờ, và kiểm tra tên tài khoản bên dưới cho đúng.",
    "Artist or band name": "Tên nghệ sĩ hoặc ban nhạc",
    "Instagram": "Instagram",
    "@yourhandle": "@taikhoancuaban",
    "This is how we’ll contact you.": "Chúng tôi sẽ liên hệ bạn qua đây.",
    "Genre": "Thể loại",
    "(optional)": "(không bắt buộc)",
    "Worship, hip hop, electronic, folk…": "Thánh ca, hip hop, nhạc điện tử, dân gian…",
    "Where you’re based": "Nơi bạn sống",
    "City, country": "Thành phố, quốc gia",
    "Where we can hear you": "Nơi chúng tôi có thể nghe nhạc của bạn",
    "Spotify, SoundCloud, YouTube…": "Spotify, SoundCloud, YouTube…",
    "Tell us about you": "Giới thiệu về bạn",
    "Your sound, your story, and why this festival matters to you.": "Âm nhạc của bạn, câu chuyện của bạn, và vì sao lễ hội này có ý nghĩa với bạn.",
    "I’ll keep an eye on my Instagram DMs.": "Tôi sẽ để ý tin nhắn Instagram.",
    "Send it": "Gửi",
    "Vendors | Open Palms Festival": "Gian hàng | Lễ hội Open Palms",
    "Phone or WhatsApp": "Điện thoại hoặc WhatsApp",
    "Phone": "Điện thoại",
    "WhatsApp (if different)": "WhatsApp (nếu khác)",
    "Zalo (if different)": "Zalo (nếu khác)",
    "Food options you offer": "Lựa chọn món bạn có",
    "Vegetarian": "Chay",
    "Vegan": "Thuần chay",
    "Halal": "Halal",
    "Kosher": "Kosher",
    "@handle": "@taikhoan",
    "Sponsors | Open Palms Festival": "Nhà tài trợ | Lễ hội Open Palms",
    "Back the weekend.": "Đồng hành cùng lễ hội.",
    "Put your name behind three days that show peace is possible. Stages, the Unity Pavilion, water stations and the welcome plaza can all carry a partner. Tell us who you are and we’ll send the sponsor deck.": "Đồng hành cùng ba ngày cho thấy hòa bình là điều có thể. Sân khấu, Nhà Đoàn Kết, điểm cấp nước và quảng trường chào đón đều có thể mang tên đối tác. Hãy cho chúng tôi biết bạn là ai, chúng tôi sẽ gửi hồ sơ tài trợ.",
    "Company or organisation": "Công ty hoặc tổ chức",
    "you@company.com": "ban@congty.com",
    "Website": "Website",
    "company.com": "congty.com",
    "What interests you": "Bạn quan tâm đến",
    "Presenting partner": "Đối tác đồng hành chính",
    "Stage partner": "Đối tác sân khấu",
    "Unity Pavilion partner": "Đối tác Nhà Đoàn Kết",
    "In-kind (product or services)": "Tài trợ hiện vật (sản phẩm hoặc dịch vụ)",
    "Not sure yet": "Chưa chắc chắn",
    "Anything else": "Thông tin khác",
    "Budget range, timing, what you’d like to get out of it.": "Ngân sách, thời gian, và điều bạn mong muốn nhận được.",
    "Send enquiry": "Gửi yêu cầu",
    "Volunteers | Open Palms Festival": "Tình nguyện viên | Lễ hội Open Palms",
    "Help run it.": "Cùng vận hành lễ hội.",
    "Open Palms runs on people. Help at the gate, on the grounds, at the bars or in the Unity Pavilion, and be part of the first one in Da Nang.": "Open Palms được vận hành bởi con người. Hãy hỗ trợ ở cổng, trong khu lễ hội, tại quầy bar hoặc Nhà Đoàn Kết, và trở thành một phần của mùa đầu tiên tại Đà Nẵng.",
    "Instagram or WhatsApp": "Instagram hoặc WhatsApp",
    "@handle or +84 …": "@taikhoan hoặc +84 …",
    "Where you’d like to help": "Bạn muốn giúp ở đâu",
    "Gate and wristbands": "Cổng và vòng tay",
    "Grounds": "Khu lễ hội",
    "Food and bars": "Ẩm thực và quầy bar",
    "Setup and teardown": "Dựng và tháo dỡ",
    "Anywhere": "Ở đâu cũng được",
    "Languages you speak": "Ngôn ngữ bạn nói",
    "English, Vietnamese…": "Tiếng Anh, tiếng Việt…",
    "Experience, skills, or why you want to be part of it.": "Kinh nghiệm, kỹ năng, hoặc vì sao bạn muốn tham gia.",
    "Sign me up": "Đăng ký cho tôi",
    "Thank you | Open Palms Festival": "Cảm ơn bạn | Lễ hội Open Palms",
    "Thank you.": "Cảm ơn bạn.",
    "We’ve got it. You’ll hear from us at the email you gave, first, before anyone else.": "Chúng tôi đã nhận được. Bạn sẽ nhận tin qua email đã để lại, trước tất cả mọi người.",
    "We’ve got it. If we want you on the lineup, we’ll message you on Instagram, so keep an eye on your DMs and message requests.": "Chúng tôi đã nhận được. Nếu bạn được chọn vào đội hình biểu diễn, chúng tôi sẽ nhắn tin qua Instagram, nên hãy để ý hộp thư và mục tin nhắn chờ.",
    "We’ve got it. We’ll email you the sponsor deck and set up a call.": "Chúng tôi đã nhận được. Chúng tôi sẽ gửi hồ sơ tài trợ qua email và hẹn một cuộc gọi.",
    "We’ve got it. We’ll email you as volunteer roles open up.": "Chúng tôi đã nhận được. Chúng tôi sẽ email cho bạn khi có vị trí tình nguyện.",
    "We’ve got it. We’ll email you the vendor pack: stall fees, power and setup.": "Chúng tôi đã nhận được. Chúng tôi sẽ email bộ tài liệu gian hàng: phí, điện và lắp đặt.",
    "Back to the site": "Về trang chủ",
    "Back": "Quay lại",
    "Open Palms Festival | Links": "Lễ hội Open Palms | Liên kết",
    "Da Nang · Summer 2027": "Đà Nẵng · Mùa hè 2027",
    "Apply to be an artist": "Đăng ký biểu diễn",
    "Apply to be a sponsor": "Đăng ký tài trợ",
    "Apply to volunteer": "Đăng ký tình nguyện",
    "A postage stamp of an open, upturned hand.": "Con tem in hình một bàn tay mở ngửa.",
    "Every gift helps build a weekend of peace.": "Mỗi món quà góp phần xây nên ba ngày hòa bình.",
    "Given through The Traveling Church, a US 501(c)(3) nonprofit.": "Quyên góp qua The Traveling Church, tổ chức phi lợi nhuận 501(c)(3) tại Mỹ.",
    "Give for peace": "Góp cho hòa bình",
    "Privacy | Open Palms Festival": "Quyền riêng tư | Lễ hội Open Palms",
    "Privacy": "Quyền riêng tư",
    "Your data, plainly.": "Dữ liệu của bạn, nói rõ ràng.",
    "Open Palms Festival is run by The Traveling Church. Here’s what we collect, why, and who helps us handle it.": "Lễ hội Open Palms do The Traveling Church tổ chức. Đây là những gì chúng tôi thu thập, lý do, và những ai giúp chúng tôi xử lý dữ liệu.",
    "What we collect": "Chúng tôi thu thập gì",
    "When you fill in a form on this site, we get what you type: usually your name, email, city and whatever else the form asks for.": "Khi bạn điền biểu mẫu trên trang này, chúng tôi nhận được những gì bạn nhập: thường là tên, email, thành phố và các thông tin khác mà biểu mẫu yêu cầu.",
    "When you sign in to the festival portal, we keep your email, name, language and role. If you sign in with Google, Google shares your name, email and profile picture with us. We never see your Google password.": "Khi bạn đăng nhập vào cổng thông tin lễ hội, chúng tôi lưu email, tên, ngôn ngữ và vai trò của bạn. Nếu bạn đăng nhập bằng Google, Google sẽ chia sẻ tên, email và ảnh đại diện của bạn với chúng tôi. Chúng tôi không bao giờ thấy mật khẩu Google của bạn.",
    "Why": "Vì sao",
    "To reply to you, to run the festival and your part in it, and to send the updates you signed up for. We don’t sell your data, and there are no ad trackers on this site.": "Để trả lời bạn, để vận hành lễ hội và phần việc của bạn trong đó, và để gửi những cập nhật bạn đã đăng ký. Chúng tôi không bán dữ liệu của bạn, và trang này không có công cụ theo dõi quảng cáo.",
    "Who helps us": "Ai giúp chúng tôi",
    "Supabase stores portal accounts, on servers in Singapore. Brevo sends our emails. FormSubmit delivers form entries to our inbox, and we keep a copy in a private Google Sheet. Listmonk runs our mailing lists. Google handles Google sign-in.": "Supabase lưu trữ tài khoản cổng thông tin trên máy chủ tại Singapore. Brevo gửi email của chúng tôi. FormSubmit chuyển các biểu mẫu đến hộp thư của chúng tôi, và chúng tôi lưu một bản sao trong Google Sheet riêng tư. Listmonk quản lý danh sách nhận tin. Google xử lý việc đăng nhập bằng Google.",
    "On your device": "Trên thiết bị của bạn",
    "The portal keeps you signed in on your device, and the site remembers your language. That’s it.": "Cổng thông tin giữ bạn đăng nhập trên thiết bị, và trang web ghi nhớ ngôn ngữ của bạn. Chỉ vậy thôi.",
    "Your choices": "Lựa chọn của bạn",
    "Every update email has an unsubscribe link. To see, fix or delete what we hold about you, email us and we’ll take care of it.": "Mỗi email cập nhật đều có liên kết hủy đăng ký. Để xem, sửa hoặc xóa thông tin chúng tôi lưu về bạn, hãy gửi email cho chúng tôi và chúng tôi sẽ xử lý.",
    "Questions": "Câu hỏi",
    "Last updated 4 December 2026": "Cập nhật lần cuối ngày 4 tháng 12 năm 2026",
    "What Open Palms Festival collects, why, and who helps us handle it.": "Những gì Lễ hội Open Palms thu thập, lý do, và những ai giúp chúng tôi xử lý dữ liệu.",
  };

  if (window.OP_VI_EXTRA) for (var k in window.OP_VI_EXTRA) VI[k] = window.OP_VI_EXTRA[k];
  // Pages that set window.OP_RU (the fundraiser portal) also offer Russian. Elsewhere Russian falls back to English.
  var RU = window.OP_RU || null;
  var KEY = "op-lang";
  var ATTRS = ["placeholder", "alt", "aria-label", "title"];
  var SKIP = { SCRIPT: 1, STYLE: 1, NOSCRIPT: 1 };
  var textNodes = [], attrNodes = [], titleEN = document.title;

  function collect() {
    var w = document.createTreeWalker(document.body, NodeFilter.SHOW_TEXT, {
      acceptNode: function (n) {
        var p = n.parentNode;
        if (!p || SKIP[p.nodeName] || p.closest("svg,.op-lang")) return NodeFilter.FILTER_REJECT;
        return n.nodeValue.trim() ? NodeFilter.FILTER_ACCEPT : NodeFilter.FILTER_REJECT;
      }
    });
    var n;
    while ((n = w.nextNode())) {
      var key = n.nodeValue.replace(/\s+/g, " ").trim();
      if (VI[key] || (RU && RU[key])) textNodes.push({ node: n, en: n.nodeValue, key: key });
    }
    document.querySelectorAll("*").forEach(function (el) {
      ATTRS.forEach(function (a) {
        var v = el.getAttribute(a);
        if (v && (VI[v.trim()] || (RU && RU[v.trim()]))) attrNodes.push({ el: el, attr: a, en: v });
      });
    });
  }

  function apply(lang) {
    var vi = lang === "vi", ru = lang === "ru" && !!RU;
    var D = vi ? VI : ru ? RU : null;
    textNodes.forEach(function (t) {
      if (!D || !D[t.key]) { t.node.nodeValue = t.en; return; }
      var lead = t.en.match(/^\s*/)[0], trail = t.en.match(/\s*$/)[0];
      t.node.nodeValue = lead + D[t.key] + trail;
    });
    attrNodes.forEach(function (a) { var k = a.en.trim(); a.el.setAttribute(a.attr, D && D[k] ? D[k] : a.en); });
    document.title = D && D[titleEN] ? D[titleEN] : titleEN;
    document.documentElement.lang = vi ? "vi" : ru ? "ru" : "en";
    document.querySelectorAll(".op-lang-dd").forEach(function (b) { var L = vi ? "vi" : ru ? "ru" : "en"; b.querySelector(".op-lang-cur").innerHTML = FLAGS[L] + "<span>" + L.toUpperCase() + "</span>"; b.setAttribute("aria-label", "Language: " + NAMES[L]); });
    document.querySelectorAll(".op-lang").forEach(function (b) {
      b.setAttribute("aria-pressed", vi ? "true" : "false");
      b.setAttribute("aria-label", vi ? "Switch to English" : "Chuyển sang tiếng Việt");
      b.querySelector(".op-lang-vi").style.display = vi ? "none" : "flex";
      b.querySelector(".op-lang-en").style.display = vi ? "flex" : "none";
    });
    // keep the choice when moving between pages of the site
    document.querySelectorAll("a[href]").forEach(function (a) {
      var h = a.getAttribute("href");
      if (!h || /^(https?:|mailto:|#)/.test(h) && !/openpalmsfestival\.com/.test(h)) return;
      try {
        var u = new URL(h, location.href);
        if (u.origin !== location.origin) return;
        if (vi || ru) u.searchParams.set("lang", vi ? "vi" : "ru"); else u.searchParams.delete("lang");
        a.setAttribute("href", u.pathname + u.search + u.hash);
      } catch (e) {}
    });
    var next = document.querySelectorAll('input[name="_next"]');
    next.forEach(function (n) {
      try {
        var u = new URL(n.value);
        if (vi || ru) u.searchParams.set("lang", vi ? "vi" : "ru"); else u.searchParams.delete("lang");
        n.value = u.toString();
      } catch (e) {}
    });
  }

  function current() {
    var q = new URLSearchParams(location.search).get("lang");
    if (q === "vi" || q === "en" || q === "ru") { try { localStorage.setItem(KEY, q); } catch (e) {} return q; }
    try { return localStorage.getItem(KEY) || "en"; } catch (e) { return "en"; }
  }

  window.opLangVI = VI;
  window.opLangRU = RU;
  var FLAGS = {
    vi: '<svg aria-hidden="true" width="30" height="20" viewBox="0 0 30 20" style="display:block;flex:none"><rect width="30" height="20" fill="#DA251D"/><polygon fill="#FFFF00" points="15,4 16.18,7.64 20,7.64 16.91,9.88 18.09,13.52 15,11.28 11.91,13.52 13.09,9.88 10,7.64 13.82,7.64"/></svg>',
    ru: '<svg aria-hidden="true" width="30" height="20" viewBox="0 0 30 20" style="display:block;flex:none;outline:1px solid #161412"><rect width="30" height="20" fill="#fff"/><rect y="6.67" width="30" height="6.67" fill="#0039A6"/><rect y="13.33" width="30" height="6.67" fill="#D52B1E"/></svg>',
    en: '<svg aria-hidden="true" width="30" height="20" viewBox="0 0 60 40" style="display:block;flex:none"><rect width="60" height="40" fill="#012169"/><path d="M0 0L60 40M60 0L0 40" stroke="#fff" stroke-width="8"/><path d="M0 0L60 40M60 0L0 40" stroke="#C8102E" stroke-width="3"/><path d="M30 0V40M0 20H60" stroke="#fff" stroke-width="12"/><path d="M30 0V40M0 20H60" stroke="#C8102E" stroke-width="7"/></svg>'
  };
  var NAMES = { en: "English", ru: "Русский", vi: "Tiếng Việt" };
  window.opLang = current;

  // Vietnamese accents sit above and below the letters, so the brand's rough-print warp
  // gets a much lighter version in Vietnamese to keep them on their letters.
  function addLightWarp() {
    var ns = "http://www.w3.org/2000/svg";
    var svg = document.createElementNS(ns, "svg");
    svg.setAttribute("width", "0"); svg.setAttribute("height", "0");
    svg.setAttribute("aria-hidden", "true"); svg.setAttribute("focusable", "false");
    svg.style.cssText = "position:absolute;left:-9999px;top:0;width:0;height:0;overflow:hidden;pointer-events:none";
    svg.innerHTML = '<filter id="op-rough-vi" x="-8%" y="-15%" width="116%" height="130%" color-interpolation-filters="sRGB">' +
      '<feTurbulence type="fractalNoise" baseFrequency="0.004 0.012" numOctaves="1" seed="7" result="t"></feTurbulence>' +
      '<feGaussianBlur in="t" stdDeviation="10" result="n"></feGaussianBlur>' +
      '<feDisplacementMap in="SourceGraphic" in2="n" scale="5" xChannelSelector="R" yChannelSelector="G" result="d"></feDisplacementMap>' +
      '<feGaussianBlur in="d" stdDeviation="1.4" result="s"></feGaussianBlur>' +
      '<feComponentTransfer in="s"><feFuncA type="linear" slope="5" intercept="-2"></feFuncA></feComponentTransfer></filter>';
    document.body.appendChild(svg);
    var st = document.createElement("style");
    st.textContent = 'html[lang="vi"] [style*="op-rough"]{filter:url(#op-rough-vi) !important}' +
      'html[lang="vi"] h1,html[lang="vi"] h2{line-height:1.12 !important}';
    document.head.appendChild(st);
  }

  function init() {
    addLightWarp();
    collect();
    document.querySelectorAll(".op-lang").forEach(function (b) {
      b.addEventListener("click", function () {
        var lang = document.documentElement.lang === "vi" ? "en" : "vi";
        try { localStorage.setItem(KEY, lang); } catch (e) {}
        apply(lang);
      });
      if (!RU) return;
      // With Russian on offer, the switch becomes a dropdown in the same button style: English, Russian, Vietnamese.
      b.style.display = "none";
      var wrap = document.createElement("div"); wrap.style.cssText = "position:relative;display:inline-block";
      var dd = document.createElement("button");
      dd.type = "button"; dd.className = "op-lang-dd"; dd.setAttribute("aria-haspopup", "true"); dd.setAttribute("aria-expanded", "false");
      dd.style.cssText = b.style.cssText; dd.style.display = "inline-flex"; dd.style.gap = "10px";
      dd.innerHTML = '<span class="op-lang-cur" style="display:flex;align-items:center;gap:8px"></span><svg aria-hidden="true" width="14" height="10" viewBox="0 0 14 10" style="display:block"><path d="M1.5 2l5.5 6 5.5-6" fill="none" stroke="#161412" stroke-width="3" stroke-linecap="square"/></svg>';
      var menu = document.createElement("div"); menu.setAttribute("role", "menu"); menu.hidden = true;
      menu.style.cssText = "position:fixed;z-index:9999;background:#F1EADB;border:3px solid #161412;min-width:190px;transform:rotate(-1deg);box-shadow:5px 5px 0 #161412";
      ["en", "ru", "vi"].forEach(function (L) {
        var o = document.createElement("button"); o.type = "button"; o.className = "op-lang-opt"; o.setAttribute("role", "menuitem"); o.setAttribute("data-lang", L);
        o.style.cssText = "display:flex;align-items:center;gap:12px;width:100%;padding:12px 16px;border:0;background:none;color:#161412;font-family:'Oswald','Arial Narrow',sans-serif;font-weight:600;font-size:17px;letter-spacing:2px;text-transform:uppercase;cursor:pointer;text-align:left";
        o.innerHTML = FLAGS[L] + "<span>" + NAMES[L] + "</span>";
        o.addEventListener("click", function () {
          try { localStorage.setItem(KEY, L); } catch (e) {}
          apply(L); menu.hidden = true; dd.setAttribute("aria-expanded", "false");
        });
        o.addEventListener("mouseenter", function () { o.style.background = "#FFD23F"; });
        o.addEventListener("mouseleave", function () { o.style.background = "none"; });
        menu.appendChild(o);
      });
      dd.addEventListener("click", function (e) { e.stopPropagation(); var r = dd.getBoundingClientRect(); menu.style.top = (r.bottom + 8) + "px"; menu.style.right = Math.max(8, document.documentElement.clientWidth - r.right) + "px"; menu.hidden = !menu.hidden; dd.setAttribute("aria-expanded", menu.hidden ? "false" : "true"); });
      window.addEventListener("scroll", function () { menu.hidden = true; dd.setAttribute("aria-expanded", "false"); }, { passive: true });
      document.addEventListener("click", function (e) { if (!wrap.contains(e.target) && !menu.contains(e.target)) { menu.hidden = true; dd.setAttribute("aria-expanded", "false"); } });
      document.addEventListener("keydown", function (e) { if (e.key === "Escape") { menu.hidden = true; dd.setAttribute("aria-expanded", "false"); } });
      wrap.appendChild(dd); document.body.appendChild(menu);
      b.parentNode.insertBefore(wrap, b.nextSibling);
    });
    apply(current());
    document.dispatchEvent(new Event("op-lang-ready"));
  }
  if (document.readyState === "loading") document.addEventListener("DOMContentLoaded", init); else init();
})();
