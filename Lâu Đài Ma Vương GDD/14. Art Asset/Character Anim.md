# Character Anim

**Character Anim** là bộ cử chỉ đặc trưng của 12 nhân vật. Che mặt và màu đi, chỉ nhìn chuyển động vẫn phải nhận ra đó là ai.

Hồ sơ: [[6.3 Character Bible]] · [[6.6 Roster Expansion]] · Hình: [[AI Art Prompt]] · Dùng ở: [[2.1 Affection]] · [[1.2 Room Mechanic]]

## Bảng nhận diện nhanh

| Nhân vật | Chất chuyển động | Tín hiệu thật lòng (từ Lv.4) |
|---|---|---|
| Lilith | Chậm, uốn lượn, luôn có chủ ý | Đuôi vẫy nhanh dù mặt vẫn tỏ ra bình thản |
| Mochi | Mềm, nảy, đi sau ý định nửa nhịp | Lõi trong ngực sáng theo nhịp tim, không tắt được |
| Aurelia | Dứt khoát, thẳng, dừng đúng điểm | Tay siết chuôi kiếm rồi buông ra |
| Sylvie | Rất ít, rất nhỏ, chính xác | Tai rung nhanh. Chỉ từ Lv.4 mới có nụ cười thật dài 1 giây |
| Seraphina | Chậm, nặng, tròn, không vội | Tháo vương miện thánh chức đặt xuống bàn |
| Victoria | Sắc, nhanh, phô bày, rồi khựng lại | Vương miện lệch mà không chỉnh lại |
| [[Nyx]] | Im lặng, liền mạch, xuất hiện và biến mất | Ngủ gật dựa vào User, dao rơi khỏi tay |
| [[Brakka]] | Nhanh, to, dùng cả người để nói | Trả lại User một đồng xu và nói miễn phí |
| [[Kaira]] | Nặng, tự tin, tiết kiệm sức | Nắm mắt xích gãy trên cổ, rồi đặt vào tay User |
| [[Ysolde]] | Lướt, chậm, như trong nhạc cổ điển | Má tái nay có một chút hồng |
| [[Tamamo]] | Uyển chuyển như múa, luôn diễn | Hạ quạt xuống và cười không diễn, hơi lệch, có lúm đồng tiền |
| [[Morrigan]] | Nặng, chắc, vụng khi nhẹ tay | Đưa bông hoa sắt, mỗi lần tặng một bông đẹp hơn |

## Bộ anim chuẩn

Mỗi nhân vật cần 8 anim và 1 tín hiệu thật lòng.

| Anim | Thời lượng | Chạy khi | Tên file |
|---|---|---|---|
| Idle | Loop 4s | Đứng chờ | `anim_<tên>_idle` |
| Idle hiếm | 5s, mỗi 30 - 60s | Idle đủ lâu, chọn ngẫu nhiên | `anim_<tên>_idle_rare` |
| Touch | 0,6s | Click nhân vật | `anim_<tên>_touch` |
| Ngượng | 1,5s | Chạm liên tiếp 5 lần, hoặc chạm vùng nhạy cảm trước Lv.4 (kèm gạt tay) | `anim_<tên>_shy` |
| Gift | 2,5s | Tặng quà | `anim_<tên>_gift` |
| Lên Level | 3s | Affection lên Level | `anim_<tên>_levelup` |
| Talk | 1s | Bấm Talk | `anim_<tên>_talk` |
| Chibi làm việc | Loop 2s | Chibi ở phòng | `anim_<tên>_chibi_work` |

- Thứ tự ưu tiên: Lên Level, Gift, Ngượng, Touch, Talk, Idle
- Anim ưu tiên cao cắt anim thấp hơn, chuyển tiếp mờ 0,15s
- Touch khi Touch đang chạy thì phát lại từ đầu, không xếp hàng
- Chibi mặc kín và chỉ diễn hài, xem [[Content Rating Rule]]

## Đổi theo Affection

| Level | Cách đứng | Ánh mắt | Khi Touch |
|---|---|---|---|
| Lv.1 | Quay người nhẹ ra ngoài, giữ khoảng cách | Nhìn rồi tránh | Phản ứng phòng thủ |
| Lv.2 | Quay thẳng về User | Nhìn lâu hơn | Có đùa lại |
| Lv.3 | Nghiêng người tới | Dõi theo con trỏ chuột | Không né |
| Lv.4 | Đứng gần, khung hình phóng 5% | Dịu lại | Tự đưa tay ra |
| Lv.5 | Thả lỏng hoàn toàn | Cười bằng mắt | Có tín hiệu thật lòng |

## Rig cho Live2D hoặc Spine

- Chung: đầu xoay 3 trục, mắt theo con trỏ, chớp mắt ngẫu nhiên 3 - 6s, thở, miệng 5 hình
- Vật lý: tóc 2 lớp, ngực, vải, phụ kiện. Biên độ theo dòng Vật lý của từng người
- Phần rig riêng: đuôi, cánh (Lilith) · đổi màu, lõi sáng, biến dạng lưới (Mochi) · tai (Sylvie, Brakka, Tamamo) · chín đuôi (Tamamo) · áo choàng (Aurelia, Nyx)
- Tách lớp khi vẽ: đầu, tóc trước, tóc sau, thân, từng tay, váy, phụ kiện, và vẽ đủ phần bị che
- Tamamo và Mochi tốn công rig nhất, nên làm sau khi đã quen với Lilith

# Bản 1.0

## Lilith

- **Chất chuyển động**: Chậm, uốn lượn, luôn có chủ ý
- **Vật lý**: Ngực và hông nảy vừa, tắt dần nhanh. Tóc và đuôi trễ sau thân 0,2s

| Anim | Cử chỉ |
|---|---|
| Idle | Dồn trọng tâm sang một hông, đuôi vẽ vòng chậm, ngón tay gõ nhẹ lên hông |
| Idle hiếm | Rót một ly rượu, lắc ly, nhấp môi rồi nháy mắt với User |
| Touch | Nghiêng người tới, cười nửa miệng, đuôi quấn quanh cổ tay User |
| Ngượng | Cánh bật xoè, vội khép lại che mặt, mắt nhìn đi chỗ khác |
| Gift | Ngửi nắp chai rượu cổ, ôm vào ngực, xoay một vòng |
| Lên Level | Búng tay, dơi tím bay ra, cúi chào kiểu quản gia |
| Talk | Một tay chống cằm, tay kia xoay lọn tóc |
| Chibi làm việc | Lắc bình pha chế, đuôi đưa ly cho khách |
| Tín hiệu thật lòng | Đuôi vẫy nhanh dù mặt vẫn tỏ ra bình thản |

## Mochi

- **Chất chuyển động**: Mềm, nảy, đi sau ý định nửa nhịp
- **Vật lý**: Toàn thân gợn sóng như nước, nảy nhiều nhất trong 12 người, tắt dần chậm 0,8s

| Anim | Cử chỉ |
|---|---|
| Idle | Thân phồng xẹp theo nhịp thở, giọt slime ở đuôi tóc rơi rồi hút ngược lên |
| Idle hiếm | Trượt chân, bẹp xuống thành vũng rồi dựng lại, giả vờ không có gì |
| Touch | Điểm chạm lõm xuống, gợn sóng lan ra, tay dính vào tay User |
| Ngượng | Chuyển từ ngọc bích sang hồng từ má lan xuống vai, hai tay che má |
| Gift | Muối tắm tan vào người, cơ thể lấp lánh, nhún nhảy tại chỗ |
| Lên Level | Lõi sáng bừng, bong bóng bay khắp khung |
| Talk | Hai ngón trỏ chạm nhau, nhìn lên rồi nhìn xuống |
| Chibi làm việc | Đẩy xô nước, trượt đi thay vì bước |
| Tín hiệu thật lòng | Lõi trong ngực sáng theo nhịp tim, không tắt được |

## Aurelia

- **Chất chuyển động**: Dứt khoát, thẳng, dừng đúng điểm
- **Vật lý**: Thân gần như không nảy, chỉ cơ căng và giãn. Giáp rung nhẹ, áo choàng bay

| Anim | Cử chỉ |
|---|---|
| Idle | Đứng nghiêm, tay đặt trên chuôi kiếm, ngực nâng theo hơi thở sâu |
| Idle hiếm | Lén nhìn quanh, cắn một miếng bánh, giấu ra sau lưng khi bị thấy |
| Touch | Giật vai, lập tức chỉnh lại tư thế, hắng giọng |
| Ngượng | Cơ bụng căng, mặt đỏ tới tai, đưa cẳng tay che mặt |
| Gift | Nhận bánh bằng hai tay, mắt sáng, cố giữ mặt nghiêm nhưng thất bại |
| Lên Level | Rút kiếm chào, quỳ một gối, ngẩng lên cười |
| Talk | Khoanh tay, gật đầu ngắn |
| Chibi làm việc | Vung kiếm gỗ vào hình nộm, lau mồ hôi |
| Tín hiệu thật lòng | Tay siết chuôi kiếm rồi buông ra |

## Sylvie

- **Chất chuyển động**: Rất ít, rất nhỏ, chính xác
- **Vật lý**: Thân gần như không nảy. Đuôi tóc và tai là phần động nhất

| Anim | Cử chỉ |
|---|---|
| Idle | Đứng yên, chỉ có tai xoay về phía tiếng động, chớp mắt chậm |
| Idle hiếm | Lật sổ, ghi hai dòng, liếc User, ghi thêm một dòng |
| Touch | Mắt hé to hơn một chút, một bên tai giật |
| Ngượng | Tai cụp hẳn xuống, kéo cổ áo che nửa mặt, thân không nhúc nhích |
| Gift | Cầm sách, lật trang đầu, ôm vào người và quay lưng, tai vểnh cao |
| Lên Level | Bắn một mũi tên lên trời, lá xanh rơi như pháo giấy |
| Talk | Nghiêng đầu 10 độ |
| Chibi làm việc | Đi tuần trên lan can, dừng lại ngắm trăng |
| Tín hiệu thật lòng | Tai rung nhanh. Chỉ từ Lv.4 mới có nụ cười thật dài 1 giây |

## Seraphina

- **Chất chuyển động**: Chậm, nặng, tròn, không vội
- **Vật lý**: Ngực, bụng dưới và đùi nặng, biên độ vừa nhưng trễ và tắt dần chậm 0,6s. Vải rủ theo

| Anim | Cử chỉ |
|---|---|
| Idle | Hai tay đan trước bụng, thân đung đưa rất nhẹ, thở sâu |
| Idle hiếm | Vươn vai, xoa vai mỏi, bật cười khi thấy User nhìn |
| Touch | Đặt tay mình lên tay User, giữ lại, nghiêng đầu cười |
| Ngượng | Khẽ hít vào, đưa tay áo che miệng, mắt vẫn nhìn thẳng |
| Gift | Pha trà, đưa User ly đầu tiên, tự uống ly sau |
| Lên Level | Chắp tay, vầng sáng nở sau lưng, cánh hoa hồng rơi |
| Talk | Vỗ nhẹ lên chỗ ngồi bên cạnh |
| Chibi làm việc | Đọc sách, kính trượt xuống mũi, đẩy lên |
| Tín hiệu thật lòng | Tháo vương miện thánh chức đặt xuống bàn |

## Victoria

- **Chất chuyển động**: Sắc, nhanh, phô bày, rồi khựng lại
- **Vật lý**: Ngực nảy nhẹ vì có corset. Váy và tóc xoăn chuyển động lớn

| Anim | Cử chỉ |
|---|---|
| Idle | Hất cằm, ngón tay gõ nhịp lên khuỷu tay, chân nhịp dưới váy |
| Idle hiếm | Tập ra lệnh trước gương, chỉnh vương miện, giật mình khi thấy User |
| Touch | Hất tay ra, hai giây sau tự nắm lại vạt áo User |
| Ngượng | Quay ngoắt đi, váy xoay theo, hé mắt nhìn lại qua vai |
| Gift | Nói không cần, giật lấy hoa hồng, ngửi lén khi quay lưng |
| Lên Level | Giơ tay, thảm đỏ trải ra, cánh hoa đỏ bùng lên |
| Talk | Chỉ tay, rồi rụt lại |
| Chibi làm việc | Ngồi ngai nhỏ, ra lệnh cho tiểu quỷ, tự dọn khi không ai nhìn |
| Tín hiệu thật lòng | Vương miện lệch mà không chỉnh lại |

# Nhân vật mở rộng

## Nyx

- **Chất chuyển động**: Im lặng, liền mạch, xuất hiện và biến mất
- **Vật lý**: Thân săn, gần như không nảy. Khăn và áo choàng trễ 0,3s

| Anim | Cử chỉ |
|---|---|
| Idle | Dựa vào mép khung hình, xoay dao găm giữa các ngón tay |
| Idle hiếm | Tan vào bóng tối, hiện ra ở phía bên kia khung |
| Touch | Bắt lấy cổ tay User theo phản xạ, nhận ra rồi buông rất chậm |
| Ngượng | Kéo mũ trùm xuống che mắt, chỉ còn thấy khoé miệng cong |
| Gift | Kiểm tra độc trước, dừng lại, rồi ăn không kiểm tra nữa |
| Lên Level | Ném dao cắt dải ruy băng trên cao, khói đen thành hình trăng khuyết |
| Talk | Đặt ngón tay lên môi |
| Chibi làm việc | Lộn trên xà nhà, thả người treo ngược |
| Tín hiệu thật lòng | Ngủ gật dựa vào User, dao rơi khỏi tay |

## Brakka

- **Chất chuyển động**: Nhanh, to, dùng cả người để nói
- **Vật lý**: Ngực, hông và đùi nảy rõ, tắt nhanh 0,4s. Khuyên và túi xu leng keng

| Anim | Cử chỉ |
|---|---|
| Idle | Tung xu rồi chụp, nhún theo nhịp, một tay chống hông |
| Idle hiếm | Đếm tiền, thấy thiếu một xu, lườm User, tìm ra xu sau tai mình |
| Touch | Cười to, vỗ đùi, huých hông vào User |
| Ngượng | Tai cụp, lấy túi tiền che mặt, xu rơi lả tả |
| Gift | Cắn thử xem vàng thật không, giơ ngón cái |
| Lên Level | Nhảy lên thùng hàng, tung mưa xu |
| Talk | Xoè tay ra giá, đếm ngón tay |
| Chibi làm việc | Cân hàng, mặc cả với tiểu quỷ |
| Tín hiệu thật lòng | Trả lại User một đồng xu và nói miễn phí |

## Kaira

- **Chất chuyển động**: Nặng, tự tin, tiết kiệm sức
- **Vật lý**: Ngực và mông chắc, nảy ít. Cơ cuộn rõ dưới da, bím tóc đung đưa

| Anim | Cử chỉ |
|---|---|
| Idle | Khoanh tay, vai nâng theo hơi thở, lắc cổ giãn cơ |
| Idle hiếm | Chống đẩy một tay, ngẩng lên rủ User đấu thử |
| Touch | Nhìn xuống, cười, gồng bắp tay cho xem |
| Ngượng | Gãi gáy, bật cười ngượng, quay vai che mặt |
| Gift | Bẻ đôi phần quà, luôn chia cho User một nửa |
| Lên Level | Đấm xuống đất, bụi bung, giơ nắm tay chiến thắng |
| Talk | Vỗ nắm đấm vào lòng bàn tay |
| Chibi làm việc | Nâng tạ đá, đám đông tiểu quỷ reo hò |
| Tín hiệu thật lòng | Nắm mắt xích gãy trên cổ, rồi đặt vào tay User |

## Ysolde

- **Chất chuyển động**: Lướt, chậm, như trong nhạc cổ điển
- **Vật lý**: Ngực mềm, nảy nhẹ và chậm. Tà váy và tóc trôi như dưới nước

| Anim | Cử chỉ |
|---|---|
| Idle | Lắc ly rượu đỏ, ngón tay lướt trên miệng ly, gần như không chớp mắt |
| Idle hiếm | Soi gương không thấy mình, thở dài, nhờ User chỉnh trâm cài |
| Touch | Nâng tay User lên, cúi chào, môi dừng ngay trước mu bàn tay |
| Ngượng | Quạt nhanh bằng găng tay, một đàn dơi nhỏ bay ra che |
| Gift | Mở thư bằng móng tay, đọc, áp vào ngực |
| Lên Level | Nến tắt rồi cháy lại màu đỏ, xoay một điệu waltz |
| Talk | Chìa tay mời, lòng bàn tay ngửa |
| Chibi làm việc | Xếp chai rượu, ngủ gật đứng |
| Tín hiệu thật lòng | Má tái nay có một chút hồng |

## Tamamo

- **Chất chuyển động**: Uyển chuyển như múa, luôn diễn
- **Vật lý**: Ngực và mông mềm, nảy vừa. Chín đuôi chuyển động lệch pha nhau 0,1s

| Anim | Cử chỉ |
|---|---|
| Idle | Quạt che nửa mặt, đuôi xoè và khép như sóng |
| Idle hiếm | Biến thành bản sao của User trong một nhịp khói, bắt chước dáng đứng |
| Touch | Gõ quạt lên tay User, cười mắt, một đuôi quấn quanh hông User |
| Ngượng | Chín đuôi dựng hết lên, rồi cuộn lại che kín người |
| Gift | Ngắm trâm cài, cài lên tóc, xoay cho xem |
| Lên Level | Múa quạt, lá đỏ cuốn thành vòng, chín đốm lửa sáng lên |
| Talk | Nghiêng quạt, đưa mắt nhìn từ dưới lên |
| Chibi làm việc | Diễn trên sân khấu, cúi chào khán giả |
| Tín hiệu thật lòng | Hạ quạt xuống và cười không diễn, hơi lệch, có lúm đồng tiền |

## Morrigan

- **Chất chuyển động**: Nặng, chắc, vụng khi nhẹ tay
- **Vật lý**: Ngực, bụng và đùi nặng, nảy chậm, mỗi bước rung nhẹ khung hình

| Anim | Cử chỉ |
|---|---|
| Idle | Búa vác vai, lau trán bằng cẳng tay để lại vệt than |
| Idle hiếm | Cố xâu một sợi chỉ, thất bại, lén bẻ cong kim cho dễ hơn |
| Touch | Đứng im như tượng vì sợ làm đau User, rồi vỗ đầu User rất khẽ |
| Ngượng | Khói bốc lên từ hai tai, kéo tạp dề che mặt |
| Gift | Ôm món quà bé xíu trong hai bàn tay to, mắt ướt |
| Lên Level | Nện búa, tia lửa bung thành hình bông hoa |
| Talk | Gật đầu, giơ ngón cái |
| Chibi làm việc | Rèn sắt, thổi nguội, ngắm thành phẩm |
| Tín hiệu thật lòng | Đưa bông hoa sắt, mỗi lần tặng một bông đẹp hơn |

# Khối lượng và thứ tự làm

- Bản 1.0: 6 x 8 = 48 anim. Đủ 12 nhân vật: 96 anim
- Làm trước cho Demo: Idle, Touch, Ngượng, Lên Level và Chibi của [[Lilith]], [[Mochi]], [[Aurelia]] (15 anim)
- Làm sau: Gift, Talk, Idle hiếm
- 3 trang phục dùng chung một bộ xương, chỉ thay hình và chỉnh lại vật lý vải
