from playwright.sync_api import APIRequestContext


class AuthAPI:
    def __init__(self, api_context: APIRequestContext):
        self.api_context = api_context

    # API 7: POST To Verify Login with valid details
    def verify_login(self, email: str, password: str):
        return self.api_context.post(
            "/api/verifyLogin",
            form={
                "email": email,
                "password": password,
            },
        )

    # API 8: POST To Verify Login without email parameter
    def verify_login_without_email(self, password: str):
        return self.api_context.post(
            "/api/verifyLogin",
            form={"password": password},
        )

    # API 9: DELETE To Verify Login (Not Supported)
    def delete_to_verify_login(self):
        return self.api_context.delete("/api/verifyLogin")