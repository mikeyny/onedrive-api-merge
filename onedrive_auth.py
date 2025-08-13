import os
import msal
import json
from dotenv import load_dotenv
import webbrowser
from urllib.parse import urlparse, parse_qs
from http.server import HTTPServer, BaseHTTPRequestHandler
import threading
import requests

# Load environment variables
load_dotenv()

TOKEN_FILE = "onedrive_token.json"

class CallbackHandler(BaseHTTPRequestHandler):
    def do_GET(self):
        query_params = parse_qs(urlparse(self.path).query)
        
        if 'code' in query_params:
            self.server.auth_code = query_params['code'][0]
            self.send_response(200)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"<h2>Success! You can close this window.</h2>")
        else:
            self.send_response(400)
            self.send_header('Content-type', 'text/html')
            self.end_headers()
            self.wfile.write(b"<h2>Authorization failed.</h2>")
    
    def log_message(self, format, *args):
        return  # Suppress logs

def save_tokens(access_token, refresh_token):
    """Save the access token and refresh token to a file."""
    token_data = {
        "access_token": access_token,
        "refresh_token": refresh_token
    }
    with open(TOKEN_FILE, 'w') as token_file:
        json.dump(token_data, token_file, indent=2)

def load_tokens():
    """Load the access token and refresh token from a file if it exists."""
    if not os.path.exists(TOKEN_FILE):
        return None, None
    
    try:
        with open(TOKEN_FILE, 'r') as token_file:
            data = json.load(token_file)
            return data.get("access_token"), data.get("refresh_token")
    except (json.JSONDecodeError, KeyError):
        return None, None

def validate_token(access_token):
    """Test if token is valid by making a simple API call."""
    headers = {'Authorization': f'Bearer {access_token}'}
    response = requests.get('https://graph.microsoft.com/v1.0/me', headers=headers)
    if response.status_code == 200:
        return response.json()
    raise Exception(f"Token validation failed: {response.status_code}")

def perform_oauth_flow(app_key, app_secret):
    """Perform the OAuth2 flow to get new access and refresh tokens."""
    scopes = ['https://graph.microsoft.com/Files.ReadWrite.All']
    tenant_id = os.getenv('TENANT_ID', 'common')
    redirect_uri = 'http://localhost:8080/callback'
    
    app = msal.ConfidentialClientApplication(
        client_id=app_key,
        client_credential=app_secret,
        authority=f'https://login.microsoftonline.com/{tenant_id}'
    )
    
    auth_url = app.get_authorization_request_url(
        scopes=scopes,
        redirect_uri=redirect_uri
    )
    
    # Start a local HTTP server to catch the callback
    server = HTTPServer(('localhost', 8080), CallbackHandler)
    server.auth_code = None
    
    # Start server in a separate thread
    server_thread = threading.Thread(target=server.serve_forever)
    server_thread.daemon = True
    server_thread.start()
    
    print("🚀 Opening browser for authentication...")
    webbrowser.open(auth_url)
    
    # Wait for the callback
    while server.auth_code is None:
        server.handle_request()
    server.shutdown()
    
    result = app.acquire_token_by_authorization_code(
        code=server.auth_code,
        scopes=scopes,
        redirect_uri=redirect_uri
    )
    
    if 'access_token' in result:
        return result['access_token'], result.get('refresh_token')
    else:
        raise Exception(f"Authentication failed: {result.get('error_description')}")

def authenticate_onedrive():
    """
    Authenticates with OneDrive using saved token or OAuth2 flow.
    Returns a OneDrive client instance.
    """
    # Get credentials from environment variables
    app_key = os.getenv('CLIENT_ID')
    app_secret = os.getenv('CLIENT_SECRET')
    
    if not app_key or not app_secret:
        print("Error: CLIENT_ID and CLIENT_SECRET environment variables must be set.")
        return None
    
    # Try existing tokens first
    access_token, refresh_token = load_tokens()
    
    if access_token:
        try:
            account_info = validate_token(access_token)
            print(f"✅ Using saved token. Authenticated as: {account_info['displayName']}")
            return access_token
        except Exception as error:
            print(f"⚠️  Saved token expired: {error}")
            print("🔄 Getting new token...")

    # Get new tokens via OAuth flow
    try:
        access_token, refresh_token = perform_oauth_flow(app_key, app_secret)
        save_tokens(access_token, refresh_token)
        
        account_info = validate_token(access_token)
        print(f"✅ Successfully authenticated as: {account_info['displayName']}")
        return access_token
        
    except Exception as error:
        print(f"❌ Error during authentication: {error}")
        return None

if __name__ == '__main__':
    access_token = authenticate_onedrive()
    
    if access_token:
        print("🎉 Authentication successful! You can now use the access_token object.")