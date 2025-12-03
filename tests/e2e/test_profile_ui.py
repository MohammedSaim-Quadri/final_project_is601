# tests/e2e/test_profile_ui.py
import pytest
from playwright.sync_api import Page, expect

def test_user_profile_update(page: Page, fastapi_server):
    """Test updating user profile info."""
    # 1. Login
    page.goto("http://127.0.0.1:8000/register")
    page.fill("#username", "prof_user")
    page.fill("#email", "prof@example.com")
    page.fill("#first_name", "Original")
    page.fill("#last_name", "Name")
    page.fill("#password", "Pass1234!")
    page.fill("#confirm_password", "Pass1234!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/login")

    page.fill("#username", "prof_user")
    page.fill("#password", "Pass1234!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/dashboard")

    # 2. Go to Profile
    page.goto("http://127.0.0.1:8000/profile")
    
    # CRITICAL FIX: Wait for the API data to load.
    # We check the "displayUsername" element which gets populated by the JS fetch.
    # By default it says "User", we wait for it to say "prof_user".
    expect(page.locator("#displayUsername")).to_contain_text("prof_user", timeout=5000)

    # 3. Verify initial data in form
    # Now we are sure the form is populated
    expect(page.locator("#first_name")).to_have_value("Original")

    # 4. Update Name
    page.fill("#first_name", "Updated")
    page.click('button:has-text("Save Changes")')

    # 5. Verify Success
    expect(page.locator("#alertBox")).to_contain_text("Profile updated successfully")
    expect(page.locator("#displayUsername")).to_contain_text("prof_user")
    
    # Reload to ensure persistence
    page.reload()
    # Again, wait for load
    expect(page.locator("#displayUsername")).to_contain_text("prof_user", timeout=5000)
    expect(page.locator("#first_name")).to_have_value("Updated")

def test_password_change_flow(page: Page, fastapi_server):
    """Test changing password and re-logging in."""
    # 1. Register & Login
    page.goto("http://127.0.0.1:8000/register")
    page.fill("#username", "pwd_user")
    page.fill("#email", "pwd@example.com")
    page.fill("#first_name", "Pwd")
    page.fill("#last_name", "Test")
    page.fill("#password", "OldPass123!")
    page.fill("#confirm_password", "OldPass123!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/login")

    page.fill("#username", "pwd_user")
    page.fill("#password", "OldPass123!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/dashboard")

    # 2. Go to Profile & Change Password
    page.goto("http://127.0.0.1:8000/profile")
    page.fill("#current_password", "OldPass123!")
    page.fill("#new_password", "NewPass123!")
    page.fill("#confirm_new_password", "NewPass123!")
    page.click('button:has-text("Update Password")')

    # 3. Verify logout happens
    expect(page.locator("#alertBox")).to_contain_text("Password changed successfully")
    page.wait_for_url("**/login")

    # 4. Login with OLD password (should fail)
    page.fill("#username", "pwd_user")
    page.fill("#password", "OldPass123!")
    page.click('button[type="submit"]')
    expect(page.locator("#errorAlert")).to_be_visible()

    # 5. Login with NEW password (should succeed)
    page.fill("#password", "NewPass123!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/dashboard")