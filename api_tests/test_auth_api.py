from playwright.sync_api import APIRequestContext
from api_pages.auth_api import AuthAPI


# API 7: POST To Verify Login with valid details
def test_verify_login_valid_details(api_context: APIRequestContext):
    auth_api = AuthAPI(api_context)

    # Apna already registered email aur password yha use kr sakte hain jo humne UI test_login.py mein use kiya hai
    email = "autoshop_test123@testmail.com"
    password = "autoshop_test123"

    # Act
    response = auth_api.verify_login(email, password)

    # Assert
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 200
    assert body["message"] == "User exists!"

    print(f"\nResponse Body: {body}")

# API 8: POST To Verify Login without email parameter
def test_verify_login_without_email(api_context: APIRequestContext):
    auth_api = AuthAPI(api_context)

    # Act
    response = auth_api.verify_login_without_email("any_password")

    # Assert: HTTP status 200, actual error JSON body ke responseCode mein
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 400
    assert body["message"] == "Bad request, email or password parameter is missing in POST request."

    print(f"\nResponse Body: {body}")

# API 9: DELETE To Verify Login
def test_delete_to_verify_login(api_context: APIRequestContext):
    auth_api = AuthAPI(api_context)

    # Act
    response = auth_api.delete_to_verify_login()

    # Assert: HTTP status 200, actual error JSON body ke responseCode mein
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 405
    assert body["message"] == "This request method is not supported."

    print(f"\nResponse Body: {body}")

# API 10: POST To Verify Login with invalid details
def test_verify_login_invalid_details(api_context: APIRequestContext):
    auth_api = AuthAPI(api_context)

    # Act: Aisa email/password bhejein jo registered nahi hai
    response = auth_api.verify_login("invalid_user_999@example.com", "wrong_pass_123")

    # Assert: HTTP status 200, actual error JSON body ke responseCode mein
    assert response.status == 200
    body = response.json()
    assert body["responseCode"] == 404
    assert body["message"] == "User not found!"

    print(f"\nResponse Body: {body}")