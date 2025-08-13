import os
import requests
from onedrive_auth import authenticate_onedrive

def upload_small_file(access_token, local_path, onedrive_path):
    """Uploads a small file (< 4 MB) to OneDrive."""
    try:
        # Check file size
        file_size = os.path.getsize(local_path)
        if file_size > 4 * 1024 * 1024:  # 4MB limit
            print(f"Error: File size ({file_size} bytes) exceeds 4MB simple upload limit.")
            return None
        
        endpoint = f"https://graph.microsoft.com/v1.0/me/drive/root:/{onedrive_path}:/content"
        
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/octet-stream'
        }
        
        with open(local_path, 'rb') as f:
            response = requests.put(endpoint, headers=headers, data=f)
        
        if response.status_code in [200, 201]:
            file_info = response.json()
            print(f"Successfully uploaded '{local_path}' to '{onedrive_path}'")
            return file_info
        else:
            print(f"API error uploading file: {response.status_code} - {response.text}")
            return None
            
    except FileNotFoundError:
        print(f"Error: Local file '{local_path}' not found.")
        return None
    except requests.RequestException as e:
        print(f"Network error uploading file: {e}")
        return None

if __name__ == '__main__':
    access_token = authenticate_onedrive()
    
    if access_token:
        # Example usage (replace with actual file paths)
        upload_small_file(access_token, "report.pdf", "reports/2024_report.pdf")
