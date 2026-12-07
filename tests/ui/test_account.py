
"""UI tests for Contact form and Account page."""

import re

import pytest
from playwright.sync_api import expect

from pages.contact_page import ContactPage
from pages.account_page import AccountPage


pytestmark = pytest.mark.ui


# ----------------------------------------------------------------
# Contact tests
# ----------------------------------------------------------------

@pytest.mark.regression
def test_contact_without_subject_shows_required_error(page):
    """Goal: verify that the contact form requires a subject.
    Precondition: first name, last name, email and message are filled.
    Expected: the subject error displays 'Subject is required'."""

    contact = ContactPage(page).open()

    contact.first_name.fill("Jane")
    contact.last_name.fill("Doe")
    contact.email.fill("jane.doe@example.com")
    contact.message.fill("I would like to ask a question.")
    contact.submit()

    expect(contact.subject_error).to_have_text("Subject is required")


# ----------------------------------------------------------------
# Account tests
# ----------------------------------------------------------------

@pytest.mark.smoke
def test_account_logged_in_user_sees_account_page(logged_in_page):
    """Goal: verify authenticated account access.
    Precondition: logged_in_page uses saved storage_state.
    Expected: account page, profile navigation and invoices navigation are visible."""

    account = AccountPage(logged_in_page).open()

    expect(logged_in_page).to_have_url(re.compile(r"/account$"))
    expect(account.title).to_be_visible()
    expect(account.nav_profile).to_be_visible()
    expect(account.nav_invoices).to_be_visible()
