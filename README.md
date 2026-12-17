# Music Playground (Học nhạc vui): cài lên iPhone không cần Xcode

Nền tảng học nhạc qua trò chơi: 29 trò, 281 màn, lộ trình 5 cấp có thử thách trùm, lộ trình ABRSM 1–8, 20 bài nhạc lý, studio (piano 88 phím có Web MIDI, guitar, luyện tai, máy đếm nhịp, sáng tác xuất MIDI), hồ sơ, huy hiệu, thử thách ngày và bảng giáo viên. Âm thanh đàn thu thật, chạy offline.

Kiến trúc và đối chiếu đặc tả: xem `ARCHITECTURE.md`. Kiểm thử logic âm nhạc: `node --test tests/music-logic.test.js`.

## Cài bằng GitHub (khuyên dùng, miễn phí, không giới hạn ngày)

Bạn có một địa chỉ web riêng dạng `https://ten-ban.github.io/music-playground/`. Mở bằng Safari rồi thêm vào màn hình chính là dùng như app. Mỗi lần cập nhật code, app tự cập nhật.

1. Tạo tài khoản tại github.com, rồi bấm **+ → New repository**: tên `music-playground`, chọn **Public**, bấm **Create repository**.
2. Cài **GitHub Desktop** (desktop.github.com), đăng nhập. Trên trang repo vừa tạo, bấm **Code → Open with GitHub Desktop** → **Clone**.
3. Giải nén gói này, chép **toàn bộ nội dung** thư mục `music-playground` (kể cả thư mục ẩn `.github`) vào thư mục vừa clone.
4. Trong GitHub Desktop: gõ tên thay đổi vào ô Summary (ví dụ "Music Playground"), bấm **Commit to main**, rồi **Push origin**.
5. Trên github.com, vào repo → **Settings → Pages → Source: GitHub Actions**.
6. Vào tab **Actions → Web (GitHub Pages) → Run workflow**. Chờ khoảng 1 phút đến khi có dấu tích xanh, địa chỉ web hiện trong kết quả.
7. Trên iPhone/iPad: mở địa chỉ đó bằng **Safari → Chia sẻ → Thêm vào MH chính**.

Muốn file cài đặt iOS thật (.ipa): tab **Actions → Build iOS (.ipa) → Run workflow**, chờ khoảng 15 phút, tải `MusicPlayground-ipa` ở cuối trang kết quả rồi cài bằng Sideloadly (Apple ID miễn phí: cài lại sau 7 ngày).

Có hai cách cài, đều **không cần Xcode**:

| | Cách 1: Web app | Cách 2: App iOS thật |
|---|---|---|
| Cần gì | Chỉ cần iPhone và trình duyệt | Máy tính Windows hoặc Mac, cáp nối iPhone, tài khoản GitHub |
| Thời gian | Khoảng 5 phút | Khoảng 30 phút lần đầu |
| Icon trên màn hình chính | Có | Có |
| Chạy offline | Có (sau lần mở đầu) | Có |
| Phát tiếng khi gạt im lặng | Không | Có |
| Thời hạn | Không giới hạn | 7 ngày với Apple ID miễn phí, sau đó cài lại |

---

## Cách 1 – Web app cài lên màn hình chính (khuyên dùng)

Dùng file **hoc-nhac-vui-web.zip**.

1. Giải nén file `hoc-nhac-vui-web.zip`, bạn sẽ có thư mục `hoc-nhac-vui`.
2. Trên máy tính, mở **app.netlify.com/drop** rồi kéo thả cả thư mục `hoc-nhac-vui` vào ô Drop. Vài giây sau bạn nhận được đường link dạng `ten-ngau-nhien.netlify.app`.
3. Tạo tài khoản Netlify miễn phí và bấm **Claim** (nhận trang) để link được giữ lâu dài. Trong phần cài đặt trang, bạn có thể đổi tên link, ví dụ `hocnhacvui.netlify.app`.
4. Trên iPhone, mở link đó bằng **Safari** (không dùng Chrome hay Zalo).
5. Bấm nút **Chia sẻ** (ô vuông có mũi tên đi lên) → **Thêm vào Màn hình chính** → **Thêm**.
6. Mở app từ icon "Học nhạc". Lần đầu, chờ vài giây cho âm thanh tải xong. Sau đó app dùng được cả khi không có mạng.

Gửi link cho học sinh là các em cũng cài được theo bước 4 và 5.

Khi muốn cập nhật app: kéo thư mục mới vào mục **Deploys** của trang trên Netlify.

---

## Cách 2 – App iOS thật, build trên máy Mac của GitHub

GitHub cho mượn máy Mac để build app, bạn không cần cài Xcode. Kết quả là file `.ipa`, sau đó bạn dùng **Sideloadly** trên Windows hoặc Mac để cài vào iPhone bằng Apple ID của mình.

> Quy trình này đã được chuẩn bị sẵn nhưng chưa được chạy thử trên máy thật. Nếu bước build báo lỗi, hãy chụp phần lỗi màu đỏ trong tab Actions để sửa.

### Bước A – Đưa dự án lên GitHub (làm một lần)
1. Tạo tài khoản miễn phí tại github.com.
2. Cài **GitHub Desktop** (desktop.github.com) và đăng nhập.
3. Giải nén `hoc-nhac-vui-ios.zip`. Trong GitHub Desktop chọn **File → Add local repository**, chọn thư mục `hoc-nhac-vui-ios`. Nếu được hỏi, bấm **create a repository**.
4. Bấm **Publish repository**. Nên **bỏ chọn** "Keep this code private": với kho công khai, GitHub cho build miễn phí. Kho riêng tư sẽ bị trừ vào số phút miễn phí hằng tháng, và máy Mac tốn phút nhanh hơn nhiều.

### Bước B – Build file .ipa
1. Mở trang kho của bạn trên github.com → tab **Actions**.
2. Chọn **Build iOS (.ipa)** → **Run workflow** → **Run workflow**.
3. Chờ khoảng 10–15 phút đến khi có dấu tích xanh.
4. Bấm vào lần chạy đó, kéo xuống phần **Artifacts**, tải **MusicPlayground-ipa**. Giải nén để lấy file `MusicPlayground.ipa`.

Mỗi lần bạn sửa thư mục `www` và bấm **Push** trong GitHub Desktop, GitHub sẽ tự build lại.

### Bước C – Cài lên iPhone bằng Sideloadly
1. Tải **Sideloadly** tại sideloadly.io và cài lên máy tính.
2. Trên Windows: cài **iTunes** và **iCloud** tải từ trang apple.com, không dùng bản trên Microsoft Store.
3. Cắm iPhone vào máy tính bằng cáp, mở khóa iPhone và chọn **Tin cậy máy tính này**.
4. Mở Sideloadly, kéo `MusicPlayground.ipa` vào, nhập Apple ID, bấm **Start** rồi nhập mật khẩu khi được hỏi. Mật khẩu chỉ gửi tới Apple.
5. Trên iPhone:
   - Vào **Cài đặt → Cài đặt chung → Quản lý VPN & Thiết bị**, chọn Apple ID của bạn → **Tin cậy**.
   - Nếu được nhắc, bật **Cài đặt → Quyền riêng tư & Bảo mật → Chế độ nhà phát triển** rồi khởi động lại máy.
6. Mở app "Music Playground".

Giới hạn của Apple ID miễn phí:
- App chỉ chạy được **7 ngày**, sau đó phải làm lại bước C. Tiến độ chơi vẫn được giữ.
- Mỗi lần chỉ có tối đa 3 app cài theo cách này trên một máy.

Muốn bỏ giới hạn 7 ngày, gửi cho học sinh qua TestFlight hoặc đưa lên App Store thì cần tài khoản Apple Developer Program (99 USD/năm). Khi có tài khoản, quy trình GitHub này có thể mở rộng để ký và gửi app lên App Store.

---

## Nếu sau này có máy Mac
Bạn có thể cài Xcode 26 trở lên và Node.js 22 trở lên, rồi chạy `npm install`, sau đó `npx cap open ios`. Trong Xcode, chọn Team là Apple ID của bạn rồi bấm Run.

---

## Cấu trúc thư mục
```
www/                      Toàn bộ app (HTML, phông chữ, icon, âm thanh). Sửa giao diện ở đây.
ios/                      Dự án iOS: icon, màn chờ, tên app, âm thanh khi gạt im lặng đã cấu hình sẵn.
.github/workflows/        Kịch bản build .ipa trên GitHub.
icon.svg                  File gốc icon app 1024 × 1024.
capacitor.config.json     Tên app và mã app (vn.hocnhacvui.app).
```

## Bản quyền nội dung đi kèm
- Âm thanh: soundfont **FluidR3_GM** của Frank Wen, giấy phép **CC BY 3.0**, bản xuất của dự án midi-js-soundfonts. Phải giữ dòng ghi nguồn ở chân trang app.
- Ký hiệu nhạc vẽ theo phông **Noto Music**. Chữ dùng phông **Baloo 2** và **Be Vietnam Pro**. Cả ba đều theo giấy phép SIL Open Font License.
