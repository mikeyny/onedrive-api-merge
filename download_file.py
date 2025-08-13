import requests
from onedrive_auth import authenticate_onedrive

def download_file(access_token, onedrive_path, local_path):
    """Downloads a file from OneDrive."""
    try:
        # Get file by path
        endpoint = f"https://graph.microsoft.com/v1.0/me/drive/root:/{onedrive_path}"
        
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        # Get file metadata
        response = requests.get(endpoint, headers=headers)
        
        if response.status_code != 200:
            print(f"Error finding file: {response.status_code} - {response.text}")
            return None
        
        file_info = response.json()
        download_url = file_info.get('@microsoft.graph.downloadUrl')
        
        if not download_url:
            print("Error: Download URL not available for this file")
            return None
        
        # Download the file
        download_response = requests.get(download_url)
        
        if download_response.status_code == 200:
            with open(local_path, 'wb') as f:
                f.write(download_response.content)
            print(f"Successfully downloaded '{onedrive_path}' to '{local_path}'")
            print(f"Metadata: Name: {file_info['name']}, Size: {file_info['size']} bytes")
            return file_info
        else:
            print(f"Error downloading file: {download_response.status_code}")
            return None
            
    except requests.RequestException as e:
        print(f"Network error downloading file: {e}")
        return None

if __name__ == '__main__':
    access_token = authenticate_onedrive()
    
    if access_token:
        # Example usage (replace with actual file paths)
        download_file(access_token, "reports/2024_report.pdf", "downloaded_report.pdf")
