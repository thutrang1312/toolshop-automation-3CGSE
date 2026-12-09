"""UI - network route interception and API response mocking (spec 3.6)."""
import json
import re

import pytest
from playwright.sync_api import expect

from pages.home_page import PRODUCT_LIST, HomePage

pytestmark = [pytest.mark.ui, pytest.mark.regression]

EMPTY_PAGE = {
    "current_page": 1,
    "data": [],
    "from": None,
    "last_page": 1,
    "per_page": 9,
    "to": None,
    "total": 0,
}


def test_home_without_images_still_lists_products(page):
    """Goal: page renders product list even when image assets are blocked.
    Precondition: image requests aborted via page.route.
    Expected: product names are visible and at least one image request was blocked."""
    blocked = []

    def block(route):
        blocked.append(route.request.url)
        route.abort()

    page.route(re.compile(r"\.(png|jpe?g|webp|avif|svg)(\?.*)?$"), block)
    home = HomePage(page).open()
    expect(home.product_names.first).to_be_visible()
    assert blocked, "no image request was blocked"


def test_home_with_empty_product_list_shows_no_results(page):
    """Goal: UI handles an empty product list response gracefully.
    Precondition: PRODUCT_LIST API mocked with EMPTY_PAGE.
    Expected: 'There are no products found.' and 0 product cards."""
    page.route(
        PRODUCT_LIST,
        lambda route: route.fulfill(status=200, content_type="application/json", body=json.dumps(EMPTY_PAGE)),
    )
    home = HomePage(page).open()
    expect(home.no_results).to_have_text("There are no products found.")
    expect(home.product_names).to_have_count(0)


def test_home_when_product_api_fails_page_stays_usable(page):
    """Goal: UI remains resilient when product list API returns HTTP 500.
    Precondition: PRODUCT_LIST API mocked with status 500.
    Expected: 0 product cards and search box remains editable."""
    page.route(PRODUCT_LIST, lambda route: route.fulfill(status=500, body="{}"))
    home = HomePage(page).open()
    expect(home.search_box).to_be_editable()
    expect(home.product_names).to_have_count(0)