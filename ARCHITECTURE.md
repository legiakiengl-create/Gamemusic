# Music Playground (Học nhạc vui): kiến trúc

## 1. Tổng quan

Ứng dụng học nhạc qua trò chơi, chạy hoàn toàn trên trình duyệt (PWA) và đóng gói iOS bằng Capacitor. Mọi dữ liệu lưu trên thiết bị (localStorage). Bản này không cần máy chủ. Lược đồ Supabase ở `supabase/schema.sql` đã sẵn cho giai đoạn đồng bộ đám mây.

**Vì sao không dùng React, Tone.js hay VexFlow?** Cả ứng dụng chỉ khoảng 330 KB JavaScript, không có bước build phức tạp, mở được offline và chạy mượt trên iPad cũ.
- **Ký hiệu nhạc:** tự vẽ bằng SVG từ glyph font Noto Music (OFL). Cách này nhẹ hơn VexFlow nhiều và kiểm soát được từng vị trí.
- **Âm thanh:** Web Audio API phát mẫu thật FluidR3_GM (CC BY 3.0) cho piano, guitar và bộ gõ. Có lớp tổng hợp dự phòng khi chưa tải xong mẫu.
- **Chuyển sang React/TypeScript sau này:** các module đã tách độc lập (xem mục 3), nên có thể bọc lại từng phần mà không phải viết lại logic.

## 2. Sơ đồ hệ thống

```
┌───────────────────────── Giao diện (index.html + CSS) ─────────────────────────┐
│ Trang chủ │ Trò chơi (Thư viện · Lộ trình 5 cấp · ABRSM) │ Lý thuyết │ Studio │ Hồ sơ │
│                lớp phủ: Bản đồ màn · Màn chơi · Bài học · Bảng giáo viên       │
└───────────────┬──────────────────────────┬──────────────────────┬──────────────┘
                │                          │                      │
        app.js (điều hướng,        gam.js (hồ sơ, XP, xu,   teacher.js (lớp, bài tập,
        vòng chơi, chấm điểm)      huy hiệu, thử thách)     bộ câu hỏi, báo cáo)
                │                          │                      │
   games.js + games2.js (29 trò)   data.js + data2.js (281 màn, 5 cấp, trùm, ABRSM)
   lib.js (20 bài lý thuyết)       studio.js (luyện tai, sáng tác, xuất MIDI)
                │
   engine.js: âm thanh (Web Audio, soundfont), ký hiệu nhạc (SVG), bàn phím, cần đàn
   io.js: micro (bắt nhịp gõ) · Web MIDI (đàn phím thật)
   theory.js: logic nhạc lý thuần (gam, quãng, hợp âm, hóa biểu, trường độ), có kiểm thử
                │
   localStorage: mpg-prof (danh sách hồ sơ) · hnv2[-id] (tiến độ từng hồ sơ) · mpg-teacher
   ↕ (giai đoạn sau) Supabase: auth + bảng ở mục 5, đồng bộ khi có mạng
```

## 3. Module

| Tệp | Vai trò |
|---|---|
| `src/js/theory.js` | Logic nhạc lý thuần, không phụ thuộc DOM, chạy được bằng Node để kiểm thử |
| `src/js/engine.js` | Âm thanh, vẽ khuông nhạc, hình nốt, tiết tấu, bàn phím, cần đàn, thế bấm, ảnh bìa |
| `src/js/io.js` | Micro: phát hiện tiếng gõ theo năng lượng, bù độ trễ. Web MIDI: note-on thành phím bấm |
| `src/js/games.js` | 20 trò gốc |
| `src/js/games2.js` | 9 trò mới: khuông đôi, lật thẻ, chuỗi âm, giữ nhịp, xây ô nhịp, cảm âm, đôi tay trên phím, xưởng guitar, ghép câu |
| `src/js/data.js`, `data2.js` | Định nghĩa trò, màn, độ khó; lộ trình 5 cấp; trùm; ABRSM 1–8 |
| `src/js/gam.js` | Hồ sơ nhiều học viên, thống kê, XP, cấp, xu, 30 huy hiệu, thử thách ngày, phần thưởng |
| `src/js/lib.js` | 20 bài nhạc lý; bộ câu hỏi giáo viên |
| `src/js/studio.js` | Luyện tai tự do, đo tốc độ, xưởng sáng tác (giai điệu, tiết tấu, hợp âm, lưu, xuất .mid) |
| `src/js/teacher.js` | Bảng giáo viên |
| `src/js/app.js` | Điều hướng, trang chủ, thư viện, lộ trình, hồ sơ, vòng chơi |

Mỗi trò chơi là một hàm `q*()` sinh một câu hỏi theo tham số của màn (`LV`), rồi gọi `ans(ok, giải_thích)`. Thêm trò mới chỉ cần viết hàm `q` và khai báo trong `data*.js`.

## 4. Đối chiếu với đặc tả

| Nhóm | Đã có |
|---|---|
| A. Đọc nốt | Note Hunter (Chim sẻ, Mèo con), Missing Note (Tháp nốt), Note Matching và Note Memory (Lật thẻ), Speed (các màn tốc độ), khóa Sol, khóa Fa, Grand Staff (Khuông đôi), Ledger (vạch phụ), Staff Detective (Thám tử giai điệu) |
| B. Tiết tấu | Rhythm Tapper (Gõ trống, có micro), Rhythm Builder và dictation (Xây ô nhịp), Beat Detective (phách mạnh), Matching (Mưa tiết tấu), Missing Beat (lấp ô nhịp), Time Signature, Duration, Dotted, Triplet, Syncopation, Metronome Challenge (Giữ nhịp: chấm lệch bằng mili giây) |
| C. Luyện tai | High/Low (Bóng bay), Same/Different, Interval, Major/Minor, Chord, Melody Memory, Pitch Matching, Perfect Pitch, Solfège (bậc Đô di động), Sound Sequence |
| D. Nhạc lý | 20 bài, mỗi bài có lý thuyết, minh họa, khuông nhạc, âm thanh, thực hành, kiểm tra nhanh |
| E. Piano | Note Finder, Keyboard Matching, Middle C, Black Key, Scale Builder, Chord Builder, Finger Number, Sight Reading, Play the Melody, Keyboard Memory; đàn 88 phím thu phóng; Web MIDI |
| F. Guitar | String ID, Fretboard Finder, Open String, Fretboard Memory (tìm mọi vị trí), Note Matching, Chord Recognition, Chord Builder, Tuning, Scale/Interval on Fretboard; cần đàn 0–12 có tên nốt |
| G. Sáng tác | Melody Maker, Rhythm Creator, Chord Progression, Musical Puzzle (Ghép câu), Compose Your Song: lưu bài và xuất MIDI |
| Cấp độ | 5 cấp từ Beginner đến Advanced: kiến thức, màn tương ứng, trùm 15 câu cần 70%, huy hiệu. Màn được xếp cấp theo `stageOf()` nên kiến thức nâng cao không lọt xuống cấp thấp. Có lộ trình ABRSM 1–8 |
| Game hóa | XP, xu, sao, 30 huy hiệu, thử thách ngày, chuỗi ngày, bảng cùng tiến (so với chính mình, không xếp hạng tiêu cực), mở khóa màn, trùm, cửa hàng ảnh đại diện |
| Giáo viên | PIN, lớp, học viên, giao bài và theo dõi, thời gian, tỉ lệ đúng, kỹ năng yếu, tiến độ cấp, báo cáo in hoặc lưu PDF, bộ câu hỏi tự tạo có nốt minh họa, nhập mã tiến độ từ máy khác |

## 5. Cơ sở dữ liệu (giai đoạn đồng bộ)

Xem `supabase/schema.sql`. Có các bảng `profiles` (học viên và giáo viên), `classes`, `class_members`, `progress` (sao từng màn), `answers_daily` (thống kê theo ngày và trò), `badges`, `assignments`, `quizzes`, `songs`. Row Level Security: học viên chỉ đọc và ghi dữ liệu của mình; giáo viên đọc dữ liệu học viên trong lớp của họ.

Khi đồng bộ, mã nguồn chỉ cần thay `save()` và `loadS()` trong `gam.js` bằng lớp đồng bộ (ghi local trước, đẩy lên khi có mạng).

## 6. Kiểm chứng nội dung âm nhạc

- `node --test tests/music-logic.test.js` chạy 18 nhóm kiểm thử:
  - Đô giữa là MIDI 60.
  - Vị trí dòng của các khóa.
  - Thứ tự dấu thăng và dấu giáng.
  - Vòng quãng 5.
  - Công thức gam trưởng cho cả 15 giọng.
  - Gam thứ.
  - Tên quãng và đảo quãng.
  - Cấu tạo hợp âm, thể đảo.
  - Trường độ, chấm dôi.
  - 4.500 tiết tấu ngẫu nhiên đủ phách.
  - Lên dây guitar.
  - Thế bấm hợp âm khớp đúng nốt.
- Kiểm thử đầu cuối (Playwright) chạy từng màn trong 306 màn (gồm trùm và kiểm tra nhanh), mở mọi trang, mọi bài học, studio, bảng giáo viên, xuất MIDI. Kết quả: 0 lỗi.
- Mỗi câu trả lời đều có giải thích. Màn kết thúc có mục "Ôn lại câu sai".

## 7. Giai đoạn

| Giai đoạn | Trạng thái |
|---|---|
| 1. Nghiên cứu, kiến trúc | Xong (tài liệu này) |
| 2. UI/UX, design system | Xong: màu, chữ Baloo 2 và Be Vietnam Pro, thẻ, sáng/tối, đáp ứng mọi màn hình |
| 3. Trò chơi | Xong: 29 trò, 281 màn |
| 4. Tài khoản, tiến độ, cấp độ | Xong ở dạng cục bộ (nhiều hồ sơ trên máy). Đăng nhập đám mây: tiếp theo |
| 5. Bảng giáo viên | Xong ở dạng cục bộ, có nhập mã tiến độ. Đồng bộ lớp qua mạng: tiếp theo |
| 6. Kiểm thử, triển khai | Có kiểm thử tự động; PWA và iOS (GitHub Actions) |

Việc tiếp theo:
- Supabase auth và đồng bộ.
- Hòa âm bốn bè và bass số (ABRSM 6–8).
- Nhận cao độ qua micro (hát đúng nốt).
- Bản Android qua Capacitor.
