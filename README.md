# OneDrive API Python Demo Application

This demo application demonstrates how to integrate with the Microsoft OneDrive API using Python. It provides a complete working example of OAuth 2.0 authentication, file operations, and error handling.

## Features

- OAuth 2.0 authentication with Microsoft Graph
- Interactive file listing
- File upload to OneDrive (up to 4MB)
- File download from OneDrive
- Error handling and retry logic
- Rate limiting handling

## Prerequisites

1. **Microsoft 365 Account**: You need access to Microsoft 365 or Outlook.com
2. **Azure App Registration**: Administrative access to create applications in Azure Active Directory
3. **Python 3.7+**: Modern Python version with pip

## Setup Instructions

### 1. Azure App Registration

1. Go to the [Azure Portal](https://portal.azure.com)
2. Navigate to Azure Active Directory > App registrations
3. Click "New registration"
4. Configure your application:
   - **Name**: OneDrive Demo App (or your preferred name)
   - **Supported account types**: Accounts in any organizational directory and personal Microsoft accounts
   - **Redirect URI**: Web platform with `http://localhost:8080/callback`
5. After registration, note your **Application (client) ID**
6. Go to "Certificates & secrets" and create a new client secret
7. Go to "API permissions" and add the following Microsoft Graph permissions:
   - `Files.ReadWrite.All` (Delegated)
   - `User.Read` (Delegated)
8. Click "Grant admin consent" if required

### 2. Environment Setup

1. Clone or download the demo files
2. Install Python dependencies:
   ```bash
   pip install -r requirements.txt
   ```

3. Create a `.env` file in the same directory as the Python script:
   ```
   CLIENT_ID=your_application_id_from_azure
   CLIENT_SECRET=your_client_secret_from_azure
   TENANT_ID=common
   REDIRECT_URI=http://localhost:8080/callback
   ```

### 3. Running the Demo

Run the demo application:
```bash
python onedrive_demo.py
```

The application will:
1. Open your browser for authentication
2. Ask you to copy the redirect URL after authorization
3. Present a menu with file operations

## Demo Menu Options

1. **List files**: Display files and folders in your OneDrive root
2. **Upload file**: Upload a local file to OneDrive (max 4MB)
3. **Download file**: Download a file using its OneDrive ID
4. **Exit**: Close the application

## Code Structure

- `onedrive_auth.py`: Handles OAuth 2.0 authentication flow with token management
- `onedrive_demo.py`: Interactive command-line demo application
- Individual focused functions for each file operation (list, upload, download)
- Comprehensive error handling and retry logic
- Modular design allowing easy integration into other projects

## Key Learning Points

This demo illustrates:
- Microsoft Graph API authentication patterns with MSAL
- Modular authentication system with token persistence
- Individual focused functions for each file operation
- Proper error handling and rate limiting strategies
- Production-ready code organization and structure
- Easy integration patterns for building larger applications

## Limitations

- Simple upload only (4MB file size limit)
- Interactive authentication (not suitable for server applications)
- Basic error handling (production apps need more comprehensive strategies)

## Next Steps

For production applications, consider:
- Implementing resumable uploads for large files
- Adding comprehensive logging and monitoring
- Using Merge.dev's unified API for multi-provider support
- Implementing token caching and refresh strategies

## Troubleshooting

**Authentication Issues**:
- Verify your Azure app permissions are granted
- Check that redirect URI matches exactly
- Ensure client secret hasn't expired

**File Operation Errors**:
- Verify file permissions in OneDrive
- Check network connectivity
- Review API rate limiting in Azure portal

**Environment Issues**:
- Confirm all dependencies are installed
- Verify .env file syntax and values
- Check Python version compatibility

## Learn More

- [Microsoft Graph Documentation](https://learn.microsoft.com/en-us/graph/)
- [MSAL Python Documentation](https://msal-python.readthedocs.io/)
- [OneDrive API Reference](https://learn.microsoft.com/en-us/graph/api/resources/onedrive)
- [Merge.dev Unified API](https://www.merge.dev/)

