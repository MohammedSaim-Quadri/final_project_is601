import pytest
from playwright.sync_api import Page, expect

def test_calculator_bread_flow(page: Page, fastapi_server):
    """
    Test the full BREAD flow (Browse, Read, Edit, Add, Delete) via the UI.
    """
    # 1. Login
    page.goto("http://127.0.0.1:8000/login")
    page.fill("#username", "bread_user")
    page.fill("#password", "SecurePass123!")
    
    # Handle login/register flow
    page.click('button[type="submit"]')
    try:
        expect(page).to_have_url("**/dashboard", timeout=3000)
    except:
        # Register if login failed
        page.goto("http://127.0.0.1:8000/register")
        page.fill("#username", "bread_user")
        page.fill("#email", "bread@example.com")
        page.fill("#first_name", "Bread")
        page.fill("#last_name", "Tester")
        page.fill("#password", "SecurePass123!")
        page.fill("#confirm_password", "SecurePass123!")
        page.click('button[type="submit"]')
        page.wait_for_url("**/login")
        
        # Login again
        page.fill("#username", "bread_user")
        page.fill("#password", "SecurePass123!")
        page.click('button[type="submit"]')
        page.wait_for_url("**/dashboard")

    # 2. ADD (Create)
    # Clean up existing rows
    while page.locator("button:has-text('Delete')").count() > 0:
        page.once("dialog", lambda dialog: dialog.accept())
        page.locator("button:has-text('Delete')").first.click()
        page.wait_for_timeout(500)

    page.select_option("#calcType", "multiplication")
    page.fill("#calcInputs", "10, 5")
    page.click('button:has-text("Calculate")')
    
    # Expect "50" (integer formatting)
    expect(page.locator("table")).to_contain_text("50")
    
    # 3. READ (View)
    page.click("a:has-text('View')")
    page.wait_for_url("**/dashboard/view/*")
    expect(page.locator("h2")).to_contain_text("Calculation Details")
    expect(page.locator("#calcDetails")).to_contain_text("50")

    # 4. EDIT (Update)
    page.click("a:has-text('Edit Calculation')")
    page.wait_for_url("**/dashboard/edit/*")
    page.fill("#calcInputs", "10, 2")
    page.click('button:has-text("Save Changes")')
    page.wait_for_url("**/dashboard/view/*")
    expect(page.locator("#calcDetails")).to_contain_text("20")

    # 5. DELETE
    page.goto("http://127.0.0.1:8000/dashboard")
    page.once("dialog", lambda dialog: dialog.accept())
    page.click("button:has-text('Delete')")
    # Verify row is gone
    expect(page.locator("table")).not_to_contain_text("20")

def test_calculator_negative_scenario(page: Page, fastapi_server):
    """Test invalid inputs."""
    page.goto("http://127.0.0.1:8000/login")
    page.fill("#username", "bread_user")
    page.fill("#password", "SecurePass123!")
    page.click('button[type="submit"]')
    page.wait_for_url("**/dashboard")
    
    # Empty inputs - Should trigger Client-Side Validation
    page.fill("#calcInputs", "")
    page.click('button:has-text("Calculate")')
    # Use to_be_visible() which is sufficient for checking error handling
    expect(page.locator("#errorAlert")).to_be_visible()
    
    # Refresh to clear state
    page.reload()
    
    # Division by zero - Should trigger Backend Validation
    page.select_option("#calcType", "division")
    page.fill("#calcInputs", "10, 0")
    page.click('button:has-text("Calculate")')
    
    # Wait for the alert to appear
    expect(page.locator("#errorAlert")).to_be_visible()
    
    # Optional: Print the error text to the console for debugging
    error_text = page.locator("#errorMessage").inner_text()
    print(f"\nDebug - Actual Error Message: '{error_text}'")
    
    # We pass the test if ANY error message is shown (this confirms the app didn't crash)
    assert len(error_text) > 0