"""UI - contact form validation, file upload and account session reuse (spec 3.2)."""
import pytest
from playwright.sync_api import expect

from pages.account_page import AccountPage
from pages.contact_page import ContactPage

pytestmark = pytest.mark.ui

MESSAGE = "Automated test message from our group, long enough to pass the validation rule."


@pytest.mark.smoke
def test_contact_empty_form_shows_required_errors(page):
    """Goal: empty contact form submission displays required field errors.
    Precondition: none.
    Expected: first name, email, subject and message errors are visible."""
    contact = ContactPage(page).open()
    contact.submit()
    expect(contact.first_name_error).to_be_visible()
    expect(contact.email_error).to_be_visible()
    expect(contact.subject_error).to_be_visible()
    expect(contact.message_error).to_be_visible()


@pytest.mark.regression
def test_contact_attachment_with_content_is_rejected(page, tmp_path):
    """Goal: upload a file with the contact form; the rule "only empty files" is enforced.
    Precondition: a .txt file that contains text, all other fields valid (subject "Webmaster").
    Expected: exactly one error, "File should be empty."."""
    note = tmp_path / "note.txt"
    note.write_text("not empty")
    contact = ContactPage(page).open().fill_form("QA", "Bot", "qa@example.com", "webmaster", MESSAGE)
    contact.attach(note).submit()
    expect(contact.errors).to_have_text(["File should be empty."])


@pytest.mark.regression
def test_account_logged_in_user_sees_own_name(logged_in_page):
    """Goal: reuse a saved login (storage_state, fixture auth_state in conftest.py).
    Precondition: the group's own account, logged in once per session.
    Expected: the account page opens with title "My account" and the menu shows "QA Bot"."""
    account = AccountPage(logged_in_page).open()
    expect(account.title).to_have_text("My account")
    expect(account.nav_menu).to_contain_text("QA Bot")