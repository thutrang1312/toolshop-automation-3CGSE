# BUG_REPORT - Toolshop BUGGY

A defect counts when: green on PROD, red on BUGGY, evidence attached (trace or screenshot), and you can say what was expected and what happened. Several red tests from one defect = one bug.

Run: `https://with-bugs.practicesoftwaretesting.com`, `https://api-with-bugs.practicesoftwaretesting.com`, `ROUTE_PREFIX="/#"` (05/12/2026 — 16 failed, 19 passed, 1 error)

| Code    | Feature                | Title                                                                         | Severity | Detected by                                                                                |
| :------ | :--------------------- | :---------------------------------------------------------------------------- | :------- | :----------------------------------------------------------------------------------------- |
| BUG-001 | Product Details / Cart | Add-to-cart toast shows error instead of confirmation message                 | High     | `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message`                 |
| BUG-002 | Cart                   | Line price shows $00.00 instead of unit price times quantity                  | High     | `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`             |
| BUG-003 | Product Search         | No-results message is missing when search finds no products                   | Medium   | `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message`            |
| BUG-004 | Authentication / Login | Empty login form does not show required email validation error                | Medium   | `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`                       |
| BUG-005 | Header Navigation      | Misspelled navigation label "Contakt" instead of "Contact"                    | Low      | `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`                    |
| BUG-006 | Products Search API    | Search API `/products/search?q=wrench` returns items without "wrench" in name | Medium   | `tests/api/test_products_api.py::test_products_search_returns_only_matching_names[wrench]` |
| BUG-007 | User Registration API  | Registration API response exposes `password` field                            | High     | `tests/api/test_users_api.py::test_register_response_does_not_expose_password`             |

---

## BUG-001 - Add-to-cart toast shows error instead of confirmation message

- Feature: Product Details / Cart
- Environment: https://with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Open https://with-bugs.practicesoftwaretesting.com/#/ and open "Claw Hammer".
  2. Set quantity (e.g., 1 or 3) and click "Add to cart".
  3. Observe the alert/toast notification displayed after clicking.
- Expected: Toast notification reads `"Product added to shopping cart."`.
- Actual: Toast notification reads `"Oeps, something went wrong."` (in `test_product_add_to_cart_shows_success_message`, the toast disappears after the 15s timeout so `Actual value: None`; in `test_product_add_quantity_three_updates_cart_badge`, the toast resolves to `"Oeps, something went wrong."`).
- Detected by: `tests/ui/test_product.py::test_product_add_to_cart_shows_success_message`
- Evidence: `docs/screenshots/BUG-001.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: `tests/ui/test_product.py::test_product_add_quantity_three_updates_cart_badge`

## BUG-002 - Line price shows $00.00 instead of unit price times quantity

- Feature: Cart
- Environment: https://with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Open "Combination Pliers" (unit price $14.15).
  2. Set quantity 2, click "Add to cart".
  3. Open the cart (`/#/checkout`).
- Expected: Line price $28.30 (14.15 x 2).
- Actual: Line price shows `$00.00` while the cart total shows `$28.30` (test output: `unit 14.15, lines [0.0]`).
- Detected by: `tests/ui/test_cart.py::test_cart_line_price_equals_unit_price_times_quantity`
- Evidence: `docs/screenshots/BUG-002.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: `tests/bdd/test_shopping_bdd.py::test_find_a_product_by_search_and_add_it_to_the_cart[pliers-Combination Pliers-2]` (`0.0` vs `28.3`) and `tests/bdd/test_shopping_bdd.py::test_find_a_product_by_search_and_add_it_to_the_cart[hammer-Claw Hammer-3]` (`0.0` vs `34.44`). Counted once.

## BUG-003 - No-results message is missing when search finds no products

- Feature: Product Search
- Environment: https://with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Open https://with-bugs.practicesoftwaretesting.com/#/.
  2. Type a non-existent keyword in the search box and submit search.
  3. Observe the product grid area when 0 products are returned.
- Expected: Message `"There are no products found."` (`data-test="no-results"`) is displayed.
- Actual: No `"There are no products found."` element is displayed (`Actual value: None`, `element(s) not found`).
- Detected by: `tests/ui/test_search.py::test_search_unknown_keyword_shows_no_results_message`
- Evidence: `docs/screenshots/BUG-003.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: `tests/ui/test_network.py::test_home_with_empty_product_list_shows_no_results`

## BUG-004 - Empty login form does not show required email validation error

- Feature: Authentication / Login
- Environment: https://with-bugs.practicesoftwaretesting.com/#/auth/login (green on PROD)
- Steps to reproduce:
  1. Open https://with-bugs.practicesoftwaretesting.com/#/auth/login.
  2. Leave both "Your E-mail _" and "Your password _" empty.
  3. Click "Login".
- Expected: Validation message `"Email is required"` is shown in `data-test="email-error"`.
- Actual: `get_by_test_id("email-error")` is not found (`Actual value: None`); the form shows `"Invalid email or password"` instead of field-level `"Email is required"`.
- Detected by: `tests/ui/test_auth.py::test_login_empty_form_shows_required_errors`
- Evidence: `docs/screenshots/BUG-004.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: none.

## BUG-005 - Misspelled navigation label "Contakt" instead of "Contact"

- Feature: Header Navigation
- Environment: https://with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Open https://with-bugs.practicesoftwaretesting.com/#/.
  2. Look at the main navigation bar at the top of the page.
- Expected: The contact link reads `"Contact"`.
- Actual: The link (`data-test="nav-contact"`) reads `"Contakt"`.
- Detected by: `tests/ui/test_navigation.py::test_header_labels_are_spelled_correctly`
- Evidence: `docs/screenshots/BUG-005.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: none.

## BUG-006 - Search API `/products/search?q=wrench` returns items without "wrench" in name

- Feature: Products Search API
- Environment: https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Send `GET https://api-with-bugs.practicesoftwaretesting.com/products/search?q=wrench`.
  2. Check the `name` field of every item in `data`.
- Expected: HTTP `200` and every returned product name contains `"wrench"` (case-insensitive).
- Actual: HTTP `200` is returned, but `data` includes products whose names do not contain `"wrench"`, such as `['Adjustable Wrench', 'Angled Spanner', 'Phillips Screwdriver', 'Circular Saw', ...]`.
- Detected by: `tests/api/test_products_api.py::test_products_search_returns_only_matching_names[wrench]`
- Evidence: `docs/screenshots/BUG-006.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: none.

## BUG-007 - Registration API response exposes `password` field

- Feature: User Registration API
- Environment: https://api-with-bugs.practicesoftwaretesting.com (green on PROD)
- Steps to reproduce:
  1. Send `POST https://api-with-bugs.practicesoftwaretesting.com/users/register` with valid registration payload (`email`, `password`, etc.).
  2. Inspect the keys in the JSON response body.
- Expected: HTTP `201` and no `"password"` key in the JSON response body.
- Actual: HTTP `201` is returned, and the JSON body includes `'password': '9d28b970e2417487392723c94daab44ce7d8b451d9cd4b9c7d4f1842098e1848'`.
- Detected by: `tests/api/test_users_api.py::test_register_response_does_not_expose_password`
- Evidence: `docs/screenshots/BUG-007.png`, trace in artifact `report-buggy`
- Notes: other red tests caused by the same defect: none.

---

## Excluded Red Tests (Not Counted as Defects)

| Red Test                                                                                     | Category        | Reason                                                                                                                     |
| :------------------------------------------------------------------------------------------- | :-------------- | :------------------------------------------------------------------------------------------------------------------------- |
| `tests/api/test_carts_api.py::test_cart_add_product_quantity_two_is_stored` (`ERROR`, `404`) | Khác môi trường | `api-with-bugs` does not provide the `/carts` endpoint (`404 {"message":"Resource not found"}`).                           |
| `tests/ui/test_contact_account.py::test_account_logged_in_user_sees_own_name`                | Khác môi trường | `BUGGY` stores the auth token in `sessionStorage`, which Playwright `storage_state` does not persist across contexts.      |
| `tests/ui/test_search.py::test_catalogue_larger_than_one_page_shows_next_page_button`        | Khác môi trường | Pagination works on `BUGGY`, but the "Next" button lacks the `data-test` attribute.                                        |
| `tests/ui/test_cart.py::test_cart_continue_shopping_returns_to_product_list`                 | Khác môi trường | `get_by_test_id("continue-shopping")` times out (`30000ms`) due to missing/different `data-test` on `BUGGY` checkout page. |
