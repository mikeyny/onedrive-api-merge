import requests
from onedrive_auth import authenticate_onedrive

def list_folder_contents(access_token, folder_path=""):
    """
    Lists the contents of a OneDrive folder, handling pagination.
    An empty folder_path represents the root directory.
    """
    try:
        endpoint = f"https://graph.microsoft.com/v1.0/me/drive/root/children"
        if folder_path:
            endpoint = f"https://graph.microsoft.com/v1.0/me/drive/root:/{folder_path}:/children"
        
        headers = {
            'Authorization': f'Bearer {access_token}',
            'Content-Type': 'application/json'
        }
        
        response = requests.get(endpoint, headers=headers)
        
        if response.status_code == 200:
            data = response.json()
            entries = data.get('value', [])
            
            # Handle pagination
            while '@odata.nextLink' in data:
                response = requests.get(data['@odata.nextLink'], headers=headers)
                if response.status_code == 200:
                    data = response.json()
                    entries.extend(data.get('value', []))
                else:
                    break
            
            for entry in entries:
                if 'folder' in entry:
                      print(f"- Folder: {entry['name']} (ID: {entry['id']}, Last Modified: {entry['lastModifiedDateTime']})")
                else:
                      print(f"- Folder: {entry['name']} (ID: {entry['id']}, Last Modified: {entry['lastModifiedDateTime']})")
                    
        else:
            print(f"API error listing folder '{folder_path}': {response.status_code} - {response.text}")

    except requests.RequestException as e:
        print(f"Network error listing folder '{folder_path}': {e}")

if __name__ == '__main__':
    access_token = authenticate_onedrive()
    
    if access_token:
        print("\nListing root folder contents:")
        list_folder_contents(access_token, "reports")  # List root
