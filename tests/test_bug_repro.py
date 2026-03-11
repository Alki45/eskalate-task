from app.http_client import Client
from app.tokens import OAuth2Token

def test_request_refreshes_invalid_token_type():
    """
    Specifically testing that if oauth2_token is a dict (or any non-OAuth2Token type),
    it triggers a refresh when an API request is made.
    """
    c = Client()
    # Set it to a dict, which the type hint allows but the original code failed to handle correctly
    c.oauth2_token = {"access_token": "dict-token", "expires_at": 10**10}
    
    # This should trigger refresh_oauth2 which sets it to "fresh-token"
    resp = c.request("GET", "/test", api=True)
    
    assert resp["headers"].get("Authorization") == "Bearer fresh-token"
    assert isinstance(c.oauth2_token, OAuth2Token)
