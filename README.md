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

**Windows (PowerShell)**

```powershell
python -m venv .venv
.\.venv\Scripts\Activate.ps1
pip install -r requirements.txt
playwright install
```

**macOS / Linux**

```bash
python3 -m venv .venv
source .venv/bin/activate
pip install -r requirements.txt
playwright install
```

### Chạy kiểm thử trên môi trường chuẩn (PROD)

Chạy toàn bộ bộ test (máy cá nhân):

```bash
pytest -n 4
```

Chạy nhóm smoke test:

```bash
pytest -m smoke
```

### Chạy kiểm thử hồi quy trên môi trường BUGGY (3 biến môi trường)

**Windows (PowerShell)**

```powershell
$env:BASE_URL = "https://with-bugs.practicesoftwaretesting.com"
$env:API_URL = "https://api-with-bugs.practicesoftwaretesting.com"
$env:ROUTE_PREFIX = "/#"

pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

**macOS / Linux**

```bash
export BASE_URL="https://with-bugs.practicesoftwaretesting.com"
export API_URL="https://api-with-bugs.practicesoftwaretesting.com"
export ROUTE_PREFIX="/#"

pytest -n 4 --tracing retain-on-failure --screenshot only-on-failure --html=report-buggy.html --self-contained-html
```

---

## 3. Bảng test case

Bộ kiểm thử gồm **36 ca**: 18 UI, 3 Route/Mocking, 13 API và 2 BDD. Mỗi bộ dữ liệu của test tham số hóa và mỗi dòng `Examples` trong BDD được tính là một ca riêng.

### UI: 18 ca

| ID        | Chức năng         | Mô tả                                   | Các bước                                                               | Input data                                      | Kết quả mong đợi                                                                |
| --------- | ----------------- | --------------------------------------- | ---------------------------------------------------------------------- | ----------------------------------------------- | ------------------------------------------------------------------------------- |
| TC-UI-001 | Tìm kiếm          | Tìm theo từ khóa hợp lệ                 | Mở trang chủ, nhập từ khóa và bấm **Search**                           | `pliers`                                        | Có kết quả và mọi tên sản phẩm chứa `pliers`                                    |
| TC-UI-002 | Tìm kiếm          | Tìm theo từ khóa không tồn tại          | Mở trang chủ, nhập từ khóa và bấm **Search**                           | `zzz-no-such-tool`                              | Hiện `There are no products found.` và có 0 thẻ sản phẩm                        |
| TC-UI-003 | Sắp xếp           | Sắp xếp giá tăng dần                    | Mở trang chủ và chọn sắp xếp giá tăng dần                              | `price,asc`                                     | Giá sản phẩm theo thứ tự tăng dần                                               |
| TC-UI-004 | Sắp xếp           | Sắp xếp giá giảm dần                    | Mở trang chủ và chọn sắp xếp giá giảm dần                              | `price,desc`                                    | Giá sản phẩm theo thứ tự giảm dần                                               |
| TC-UI-005 | Phân trang        | Hiển thị nút sang trang tiếp theo       | Xác nhận qua API rằng danh mục có nhiều hơn một trang rồi mở trang chủ | `total > per_page`                              | Sản phẩm và nút **Next** hiển thị                                               |
| TC-UI-006 | Bộ lọc            | Lọc theo danh mục Hammer                | Mở trang chủ và chọn danh mục **Hammer**                               | `Hammer`                                        | Có kết quả và mọi tên sản phẩm chứa `hammer`                                    |
| TC-UI-007 | Thanh trượt giá   | Giới hạn giá tối đa ở 20                | Chọn tay nắm bên phải của thanh trượt rồi nhấn `PageDown` bốn lần      | Giá tối đa `20`                                 | Thanh trượt hiển thị `20`, danh sách có sản phẩm và mọi giá đều ≤ 20            |
| TC-UI-008 | Chi tiết sản phẩm | Cập nhật số lượng trên badge giỏ hàng   | Mở **Claw Hammer**, chọn số lượng 3 và thêm vào giỏ                    | `Claw Hammer`, số lượng `3`                     | Có thông báo thêm hàng và badge hiển thị `3`                                    |
| TC-UI-009 | Chi tiết sản phẩm | Hiển thị thông báo thêm hàng thành công | Mở **Combination Pliers** và bấm **Add to cart**                       | `Combination Pliers`                            | Hiện `Product added to shopping cart.`                                          |
| TC-UI-010 | Giỏ hàng          | Tính thành tiền và tổng giỏ             | Thêm 2 **Combination Pliers** rồi mở giỏ                               | `Combination Pliers`, số lượng `2`              | Có một dòng hàng, thành tiền bằng đơn giá nhân 2 và tổng giỏ bằng tổng các dòng |
| TC-UI-011 | Giỏ hàng          | Quay lại danh sách sản phẩm             | Thêm **Hammer**, mở giỏ và bấm **Continue Shopping**                   | `Hammer`, số lượng `1`                          | Danh sách sản phẩm trên trang chủ hiển thị                                      |
| TC-UI-012 | Xác thực          | Đăng nhập bằng email không tồn tại      | Mở trang đăng nhập, nhập thông tin và gửi biểu mẫu                     | `nobody-here@example.com`, `Wrong-Password-123` | Hiện `Invalid email or password` và vẫn ở trang đăng nhập                       |
| TC-UI-013 | Xác thực          | Gửi biểu mẫu đăng nhập trống            | Mở trang đăng nhập và gửi biểu mẫu trống                               | Email và mật khẩu rỗng                          | Hiện `Email is required` và `Password is required`                              |
| TC-UI-014 | Liên hệ           | Gửi biểu mẫu Contact trống              | Mở trang Contact và gửi biểu mẫu trống                                 | Các trường để trống                             | Hiển thị lỗi bắt buộc cho tên, email, chủ đề và nội dung                        |
| TC-UI-015 | Tải tệp lên       | Từ chối tệp đính kèm có nội dung        | Điền biểu mẫu Contact hợp lệ, đính kèm `note.txt` rồi gửi              | Tệp chứa `not empty`, chủ đề `Webmaster`        | Hiện đúng một lỗi `File should be empty.`                                       |
| TC-UI-016 | Tài khoản         | Hiển thị tên người dùng đã đăng nhập    | Dùng lại phiên đăng nhập đã lưu và mở trang tài khoản                  | Phiên đăng nhập của `QA Bot`                    | Tiêu đề là `My account` và menu chứa `QA Bot`                                   |
| TC-UI-017 | Điều hướng        | Kiểm tra nhãn Contact và Search         | Mở trang chủ và đọc nhãn liên kết Contact, nút Search                  | Không có                                        | Hai nhãn lần lượt là `Contact` và `Search`                                      |
| TC-UI-018 | Tab mới           | Mở liên kết GitHub ở chân trang         | Mở trang chủ, bấm liên kết GitHub và kiểm tra hai tab                  | Liên kết GitHub ở chân trang                    | Tab mới trỏ đến repo Toolshop và danh sách sản phẩm vẫn hiển thị ở tab cũ       |

### Route / Mocking: 3 ca

| ID           | Chức năng        | Mô tả                                | Các bước                                                  | Input data             | Kết quả mong đợi                                         |
| ------------ | ---------------- | ------------------------------------ | --------------------------------------------------------- | ---------------------- | -------------------------------------------------------- |
| TC-ROUTE-001 | Chặn tài nguyên  | Hiển thị sản phẩm khi ảnh bị chặn    | Dùng `page.route()` chặn yêu cầu tải ảnh rồi mở trang chủ | Yêu cầu tải tệp ảnh    | Ít nhất một yêu cầu ảnh bị chặn và sản phẩm vẫn hiển thị |
| TC-ROUTE-002 | Giả lập phản hồi | Hiển thị trạng thái danh sách rỗng   | Giả lập API danh sách trả kết quả rỗng rồi mở trang chủ   | HTTP `200`, `data: []` | Hiện `There are no products found.` và có 0 thẻ sản phẩm |
| TC-ROUTE-003 | Giả lập lỗi      | Ô tìm kiếm vẫn dùng được khi API lỗi | Giả lập API danh sách trả lỗi rồi mở trang chủ            | HTTP `500`             | Ô tìm kiếm vẫn nhập được và có 0 thẻ sản phẩm            |

### API: 13 ca

| ID         | Chức năng          | Mô tả                                     | Các bước                                             | Input data                               | Kết quả mong đợi                                                                     |
| ---------- | ------------------ | ----------------------------------------- | ---------------------------------------------------- | ---------------------------------------- | ------------------------------------------------------------------------------------ |
| TC-API-001 | Trạng thái         | Kiểm tra trạng thái dịch vụ               | Gửi `GET /status`                                    | Không có                                 | HTTP `200` và `app_name` là `Toolshop`                                               |
| TC-API-002 | Danh sách sản phẩm | Kiểm tra cấu trúc JSON và phân trang      | Gửi `GET /products` và kiểm tra phản hồi             | `page=1`                                 | HTTP `200`, đủ trường phân trang, sản phẩm có ID hợp lệ, tên không rỗng và giá dương |
| TC-API-003 | Tìm kiếm sản phẩm  | Kiểm tra từ khóa pliers                   | Đọc từ khóa trong JSON rồi gọi API tìm kiếm          | `q=pliers`                               | HTTP `200`, có kết quả và mọi tên chứa `pliers`                                      |
| TC-API-004 | Tìm kiếm sản phẩm  | Kiểm tra từ khóa hammer                   | Đọc từ khóa trong JSON rồi gọi API tìm kiếm          | `q=hammer`                               | HTTP `200`, có kết quả và mọi tên chứa `hammer`                                      |
| TC-API-005 | Tìm kiếm sản phẩm  | Kiểm tra từ khóa saw                      | Đọc từ khóa trong JSON rồi gọi API tìm kiếm          | `q=saw`                                  | HTTP `200`, có kết quả và mọi tên chứa `saw`                                         |
| TC-API-006 | Tìm kiếm sản phẩm  | Kiểm tra từ khóa wrench                   | Đọc từ khóa trong JSON rồi gọi API tìm kiếm          | `q=wrench`                               | HTTP `200`, có kết quả và mọi tên chứa `wrench`                                      |
| TC-API-007 | Xác thực           | Kiểm tra yêu cầu hồ sơ thiếu token        | Gửi `GET /users/me` không kèm token                  | Không có header xác thực                 | HTTP `401`                                                                           |
| TC-API-008 | Sản phẩm           | Kiểm tra ID sản phẩm không tồn tại        | Gửi `GET` cho ID sản phẩm không tồn tại              | `/products/does-not-exist`               | HTTP `404`                                                                           |
| TC-API-009 | Đăng ký            | Từ chối dữ liệu đăng ký rỗng              | Gửi `POST /users/register` với body rỗng             | `{}`                                     | HTTP `422` và có lỗi cho `email` và `password`                                       |
| TC-API-010 | Đăng ký            | Kiểm tra dữ liệu phản hồi sau khi đăng ký | Đăng ký tài khoản kiểm thử và kiểm tra JSON phản hồi | Dữ liệu tài khoản kiểm thử hợp lệ        | HTTP `201` và JSON không chứa trường `password`                                      |
| TC-API-011 | Đăng nhập          | Nhận Bearer token khi đăng nhập hợp lệ    | Gửi yêu cầu đăng nhập bằng tài khoản kiểm thử        | Email và mật khẩu của tài khoản kiểm thử | HTTP `200`, `token_type` là `bearer` và `access_token` là chuỗi không rỗng           |
| TC-API-012 | Hồ sơ              | Trả về đúng hồ sơ theo token              | Gửi `GET /users/me` với Bearer token hợp lệ          | Token của tài khoản kiểm thử             | HTTP `200` và email trùng email tài khoản kiểm thử                                   |
| TC-API-013 | Giỏ hàng           | Lưu đúng sản phẩm và số lượng             | Tạo giỏ mới, thêm sản phẩm rồi đọc lại giỏ           | ID sản phẩm lấy từ API, số lượng `2`     | Giỏ có một mặt hàng với đúng ID sản phẩm và số lượng `2`                             |

### BDD: 2 ca

| ID         | Chức năng            | Mô tả                                  | Các bước                                                              | Input data                                   | Kết quả mong đợi                                                                             |
| ---------- | -------------------- | -------------------------------------- | --------------------------------------------------------------------- | -------------------------------------------- | -------------------------------------------------------------------------------------------- |
| TC-BDD-001 | Tìm kiếm và giỏ hàng | Tìm và thêm Combination Pliers vào giỏ | Tìm theo từ khóa, mở sản phẩm, chọn số lượng, thêm vào giỏ rồi mở giỏ | `pliers`, `Combination Pliers`, số lượng `2` | Giỏ có đúng một dòng sản phẩm, thành tiền bằng đơn giá nhân 2 và tổng giỏ bằng tổng các dòng |
| TC-BDD-002 | Tìm kiếm và giỏ hàng | Tìm và thêm Claw Hammer vào giỏ        | Tìm theo từ khóa, mở sản phẩm, chọn số lượng, thêm vào giỏ rồi mở giỏ | `hammer`, `Claw Hammer`, số lượng `3`        | Giỏ có đúng một dòng sản phẩm, thành tiền bằng đơn giá nhân 3 và tổng giỏ bằng tổng các dòng |

---

## 4. Badge CI, Ảnh CI và Trace Viewer

Badge CI ở đầu README dẫn đến kết quả chạy GitHub Actions.

### Kết quả CI

![Kết quả CI trên Chromium, Firefox và WebKit](docs/screenshots/ci-green.png)

### Playwright Trace Viewer

![Các bước thực thi trong Playwright Trace Viewer](docs/screenshots/trace-viewer.png)

---

## 5. Vì sao chọn cấu hình chạy song song

| Ở đâu         | Cấu hình            | Vì sao                                                                                                                                        |
| ------------- | ------------------- | --------------------------------------------------------------------------------------------------------------------------------------------- |
| Máy cá nhân   | `pytest -n 4`       | Nhanh gần gấp đôi chạy tuần tự. Không dùng `-n auto`: máy nhiều nhân mở quá nhiều trình duyệt vào site công khai thì gặp `Page.goto: Timeout` |
| CI, job test  | `-n 2 --reruns 1`   | Máy GitHub có 2 nhân. Chạy lại 1 lần để vượt một lần mạng chập chờn; đỏ cả 2 lần là lỗi thật                                                  |
| CI, job buggy | `-n 2`, không rerun | Lỗi thật không mất khi chạy lại                                                                                                               |

---

## 6. Sử dụng AI

Nhóm không dùng AI.
