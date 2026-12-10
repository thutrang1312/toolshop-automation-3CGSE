# Toolshop Automation (`toolshop-automation-3CGSE`)

[![CI](https://github.com/thutrang1312/toolshop-automation-3CGSE/actions/workflows/ci.yml/badge.svg)](https://github.com/thutrang1312/toolshop-automation-3CGSE/actions)

Báo cáo lỗi chi tiết khi chạy hồi quy trên môi trường `with-bugs`: [docs/BUG_REPORT.md](docs/BUG_REPORT.md).

---

## 1. Phân công công việc

| Thành viên           | Tài khoản GitHub | Phần phụ trách                                                                                                                                                                                        |
| :------------------- | :--------------- | :---------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------------- |
| Trần Thị Thu Trang   | `thutrang1312`   | **PR 1:** Khởi tạo cấu trúc dự án, Page Objects (`pages/`), UI tests (`tests/ui/`), API tests (`tests/api/`), BDD scenarios (`tests/bdd/`) và cấu hình GitHub Actions CI (`.github/workflows/ci.yml`) |
| Phạm Thảo Giang      | `thaogiang0405`  | **PR 2:** Siết chặt assertion bắt lỗi trên môi trường `with-bugs`, bổ sung test cases, hoàn thiện tài liệu và đối chiếu luồng kiểm thử                                                                |
| Nguyễn Hoàng Mỹ Dung | `mydung1233`     | **PR 3:** Chạy kiểm thử hồi quy trên môi trường `with-bugs`, tổng hợp & xác minh 7 lỗi trong `docs/BUG_REPORT.md` kèm ảnh bằng chứng, hoàn thiện `README.md`                                          |

---

## 2. Hướng dẫn cài đặt và chạy

### Cài đặt môi trường

- **Windows (PowerShell):**
  ```powershell
  python -m venv .venv
  .\.venv\Scripts\Activate.ps1
  pip install -r requirements.txt
  playwright install
  ```

````

* **macOS / Linux:**
```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install

````

### Chạy kiểm thử trên môi trường chuẩn (PROD)

- **Chạy toàn bộ bộ test (máy cá nhân):**

```bash
pytest -n 4

```

- **Chạy nhóm smoke test:**

```bash
pytest -m smoke

```

### Chạy kiểm thử hồi quy trên môi trường BUGGY (3 biến môi trường)

- **Windows (PowerShell):**

```powershell
$env:BASE_URL="[https://with-bugs.practicesoftwaretesting.com](https://with-bugs.practicesoftwaretesting.com)"
$env:API_URL="[https://api-with-bugs.practicesoftwaretesting.com](https://api-with-bugs.practicesoftwaretesting.com)"
$env:ROUTE_PREFIX="/#"

pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html

```

- **macOS / Linux:**

```bash
export BASE_URL=[https://with-bugs.practicesoftwaretesting.com](https://with-bugs.practicesoftwaretesting.com)
export API_URL=[https://api-with-bugs.practicesoftwaretesting.com](https://api-with-bugs.practicesoftwaretesting.com)
export ROUTE_PREFIX=/#

pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html

```

---

## 3. Bảng test case

| ID    | Chức năng              | Mô tả                                                                         | Các bước                                                                                              | Input data                                                    | Kết quả mong đợi                                                                |
| ----- | ---------------------- | ----------------------------------------------------------------------------- | ----------------------------------------------------------------------------------------------------- | ------------------------------------------------------------- | ------------------------------------------------------------------------------- |
| TC-01 | Tìm kiếm sản phẩm      | Tìm kiếm với từ khóa hợp lệ chỉ hiển thị sản phẩm khớp                        | 1. Mở trang chủ; 2. Nhập từ khóa vào ô tìm kiếm; 3. Bấm nút Search                                    | `keyword = "Pliers"`                                          | Danh sách chỉ hiển thị các sản phẩm có tên chứa từ khóa `"Pliers"`              |
| TC-02 | Tìm kiếm sản phẩm      | Tìm kiếm với từ khóa không tồn tại hiển thị thông báo rỗng                    | 1. Mở trang chủ; 2. Nhập từ khóa không có trong hệ thống; 3. Bấm Search                               | `keyword = "xyznotfound123"`                                  | Hiển thị thông báo không tìm thấy sản phẩm nào (`There are no products found.`) |
| TC-03 | Sắp xếp sản phẩm       | Sắp xếp danh sách sản phẩm theo giá tăng dần/giảm dần                         | 1. Mở trang chủ; 2. Chọn tiêu chí sắp xếp giá ở dropdown Sort                                         | `Sort = "Price (Low - High)"`                                 | Danh sách sản phẩm được sắp xếp đúng thứ tự giá tăng dần                        |
| TC-04 | Phân trang             | Danh sách nhiều hơn 1 trang hiển thị nút chuyển trang tiếp theo               | 1. Mở trang chủ; 2. Cuộn xuống thanh phân trang cuối danh sách                                        | Không có                                                      | Hiển thị nút chuyển trang tiếp theo (`Next`) và có thể bấm sang trang 2         |
| TC-05 | Bộ lọc danh mục        | Lọc theo danh mục Hammer chỉ hiển thị sản phẩm thuộc nhóm Hammer              | 1. Mở trang chủ; 2. Tích chọn checkbox danh mục `Hammer` ở thanh bộ lọc                               | `Category = "Hammer"`                                         | Tất cả sản phẩm hiển thị đều thuộc loại Hammer                                  |
| TC-06 | Bộ lọc thanh trượt giá | Kéo thanh trượt giá tối đa 20 chỉ hiển thị sản phẩm có giá $\le 20$           | 1. Mở trang chủ; 2. Kéo thanh trượt giá tối đa về mốc `20`                                            | `Max price = 20`                                              | Mọi sản phẩm hiển thị đều có đơn giá $\le \$20.00$                              |
| TC-07 | Chi tiết sản phẩm      | Thêm số lượng 3 sản phẩm cập nhật đúng badge giỏ hàng                         | 1. Mở chi tiết 1 sản phẩm; 2. Tăng số lượng lên `3`; 3. Bấm `Add to cart`                             | `quantity = 3`                                                | Biểu tượng giỏ hàng (cart badge) hiển thị số lượng `3`                          |
| TC-08 | Chi tiết sản phẩm      | Thêm sản phẩm vào giỏ hàng hiển thị thông báo thành công                      | 1. Mở chi tiết 1 sản phẩm; 2. Bấm `Add to cart`                                                       | Sản phẩm còn hàng                                             | Hiển thị thông báo toast xác nhận đã thêm sản phẩm vào giỏ hàng                 |
| TC-09 | Giỏ hàng               | Thành tiền từng dòng bằng đơn giá nhân số lượng                               | 1. Thêm sản phẩm vào giỏ với số lượng $> 1$; 2. Mở trang giỏ hàng                                     | `quantity = 2`                                                | Giá trị cột thành tiền (`Line total`) bằng `Unit price * Quantity`              |
| TC-10 | Giỏ hàng               | Nút Continue Shopping quay về trang danh sách sản phẩm                        | 1. Mở trang giỏ hàng; 2. Bấm nút `Continue Shopping`                                                  | Giỏ hàng có sẵn sản phẩm                                      | Điều hướng về trang chủ hiển thị danh sách sản phẩm                             |
| TC-11 | Xác thực               | Đăng nhập sai email/mật khẩu báo lỗi thông tin không hợp lệ                   | 1. Mở trang Login; 2. Nhập email không tồn tại và mật khẩu; 3. Bấm `Login`                            | `email = "unknown@example.com"`, `password = "WrongPass123!"` | Hiển thị thông báo lỗi `Invalid email or password`                              |
| TC-12 | Xác thực               | Đăng nhập để trống form hiển thị lỗi bắt buộc nhập                            | 1. Mở trang Login; 2. Để trống email và mật khẩu; 3. Bấm `Login`                                      | `email = ""`, `password = ""`                                 | Hiển thị thông báo yêu cầu nhập đầy đủ Email và Password                        |
| TC-13 | Liên hệ (Contact)      | Gửi form liên hệ rỗng hiển thị các lỗi bắt buộc nhập                          | 1. Mở trang Contact; 2. Để trống toàn bộ trường; 3. Bấm `Send`                                        | Tất cả trường rỗng                                            | Hiển thị thông báo lỗi bắt buộc cho các trường thiếu thông tin                  |
| TC-14 | Liên hệ (Contact)      | Tải lên tệp đính kèm có nội dung (khác 0 byte) bị từ chối                     | 1. Mở trang Contact; 2. Điền thông tin hợp lệ; 3. Đính kèm file `.txt` có nội dung; 4. Bấm `Send`     | File `.txt` có dung lượng $> 0$ byte                          | Hệ thống từ chối tệp đính kèm có nội dung theo quy định của form Contact        |
| TC-15 | Tài khoản              | Người dùng đã đăng nhập nhìn thấy đúng tên của mình trên thanh điều hướng     | 1. Đăng nhập bằng tài khoản hợp lệ; 2. Kiểm tra menu tài khoản ở header                               | Tài khoản đã đăng ký qua API                                  | Menu điều hướng hiển thị đúng họ tên người dùng đang đăng nhập                  |
| TC-16 | Điều hướng             | Các nhãn trên thanh điều hướng (Header) viết đúng chính tả                    | 1. Mở trang chủ; 2. Kiểm tra text các mục trên thanh Header                                           | Không có                                                      | Các mục `Home`, `Categories`, `Contact`, `Sign in` hiển thị đúng chính tả       |
| TC-17 | Điều hướng             | Liên kết GitHub ở Footer mở ra trong tab trình duyệt mới                      | 1. Mở trang chủ; 2. Cuộn xuống Footer và bấm liên kết GitHub                                          | Không có                                                      | Mở ra trang mới (`target="_blank"`) trỏ tới repository GitHub                   |
| TC-18 | Network Route          | Chặn tải tài nguyên hình ảnh trên trang chủ                                   | 1. Dùng `page.route()` chặn các request ảnh; 2. Mở trang chủ                                          | Route abort `**/*.{png,jpg,jpeg,webp}`                        | Trang chủ vẫn tải thành công danh sách sản phẩm mà không treo giao diện         |
| TC-19 | Network Route          | Giả lập API trả về danh sách sản phẩm rỗng                                    | 1. Dùng `page.route()` trả về JSON rỗng cho API `/products`; 2. Mở trang chủ                          | HTTP 200, `data: []`                                          | Giao diện hiển thị trạng thái không có sản phẩm mà không bị lỗi crash           |
| TC-20 | Network Route          | Giả lập API trả về lỗi máy chủ HTTP 500                                       | 1. Dùng `page.route()` trả về status 500 cho API `/products`; 2. Mở trang chủ                         | HTTP 500                                                      | Ứng dụng xử lý lỗi mượt mà, không văng ngoại lệ chưa bắt                        |
| TC-21 | API Testing            | Kiểm tra danh sách sản phẩm, chi tiết sản phẩm, lỗi 4xx và xác thực token     | 1. Gửi request `GET/POST/PUT/DELETE` bằng `APIRequestContext`; 2. Kiểm tra status code và schema JSON | Token đăng nhập hợp lệ / dữ liệu không hợp lệ                 | Trả về đúng mã HTTP (200/201/401/404/422) và đúng cấu trúc trường dữ liệu JSON  |
| TC-22 | BDD End-to-End         | Luồng nghiệp vụ Tìm kiếm $\rightarrow$ Thêm giỏ hàng $\rightarrow$ Thanh toán | 1. Tìm kiếm sản phẩm từ bảng `Examples`; 2. Thêm vào giỏ hàng; 3. Thực hiện quy trình thanh toán      | Dữ liệu từ `Scenario Outline`                                 | Hoàn tất đặt hàng thành công và hiển thị xác nhận thanh toán                    |

---

## 4. Badge CI, Ảnh CI và Trace Viewer

- **Badge CI:** Hiển thị trực tiếp ở đầu file `README.md` (liên kết tới workflow `.github/workflows/ci.yml`).
- **Ảnh bằng chứng CI & Trace Viewer:**
- — Kết quả chạy CI xanh trên GitHub Actions (`docs/screenshots/ci-green.png`).
- — Cửa sổ Playwright Trace Viewer kiểm tra từng bước thực thi ở Sprint 2 (`docs/screenshots/trace-viewer.png`).

---

## 5. Vì sao chọn cấu hình chạy song song

| Ở đâu         | Cấu hình            | Vì sao                                                                                                                                        |
| ------------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Máy cá nhân   | `pytest -n 4`       | Nhanh gần gấp đôi chạy tuần tự. Không dùng `-n auto`: máy nhiều nhân mở quá nhiều trình duyệt vào site công khai thì gặp `Page.goto: Timeout` |
| CI, job test  | `-n 2 --reruns 1`   | Máy GitHub có 2 nhân. Chạy lại 1 lần để vượt một lần mạng chập chờn; đỏ cả 2 lần là lỗi thật                                                  |
| CI, job buggy | `-n 2`, không rerun | Lỗi thật không mất khi chạy lại                                                                                                               |

---

## 6. Sử dụng AI

_(Lưu ý: Nếu nhóm có dùng AI ở test nào thì điền bảng dưới đây kèm đủ 2 commit hash `AI draft` và commit sửa; nếu nhóm **không dùng AI** ở bất kỳ test nào thì xóa bảng này và chỉ để lại đúng dòng: `Nhóm không dùng AI.`)_

| Test                                               | Công cụ              | AI viết gì                                        | Sai ở đâu                                                                                                      | Nhóm sửa thành                                                                                                                              | Commit                                  |
| -------------------------------------------------- | -------------------- | ------------------------------------------------- | -------------------------------------------------------------------------------------------------------------- | ------------------------------------------------------------------------------------------------------------------------------------------- | --------------------------------------- |
| `test_contact_attachment_with_content_is_rejected` | Claude Code / Gemini | Sinh khung hàm kiểm thử tải tệp lên trang Contact | Dùng locator bịa / `wait_for_timeout` / assertion lỏng hoặc gọi trực tiếp `page.locator()` thay vì Page Object | Chuyển toàn bộ thao tác sang `ContactPage`, bỏ `wait_for_timeout`, dùng web-first assertion `expect(...)` kiểm tra thông báo từ chối cụ thể | `<hash-1>` (AI draft), `<hash-2>` (sửa) |

```

```
