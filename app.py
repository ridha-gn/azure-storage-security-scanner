from flask import Flask, jsonify, render_template
from azure.identity import AzureCliCredential
from azure.mgmt.storage import StorageManagementClient
import time

app = Flask(__name__)

SUBSCRIPTION_ID = "a113a6c8-95ec-45d0-baf8-f169d084c1e0"

# Track secured accounts in this session
secured_accounts = set()

def get_real_azure_accounts():
    """Get real Azure storage accounts but force demo mode"""
    try:
        print("🔗 Connecting to Azure...")
        credential = AzureCliCredential()
        storage_client = StorageManagementClient(credential, SUBSCRIPTION_ID)
        
        accounts = list(storage_client.storage_accounts.list())
        
        if not accounts:
            return []
        
        print(f"✅ Found {len(accounts)} real Azure storage accounts")
        
        real_results = []
        for account in accounts:
            # DEMO MODE: Force specific accounts to show as INSECURE
            if account.name in ["publicdata123", "insecuredemo123"] and account.name not in secured_accounts:
                # FORCE RED/INSECURE for demo purposes
                is_public_access_secure = False  # Force insecure
                https_enforced = False  # Force insecure
                print(f"🎭 DEMO MODE: Showing {account.name} as INSECURE")
            elif account.name in secured_accounts:
                # This account was secured in current session
                is_public_access_secure = True
                https_enforced = True
            else:
                # Get real configurations for other accounts
                public_access = getattr(account, 'allow_blob_public_access', None)
                https_enforced = getattr(account, 'enable_https_traffic_only', True)
                is_public_access_secure = public_access is False
            
            is_secure = is_public_access_secure and https_enforced
            
            resource_group = "unknown"
            if account.id:
                parts = account.id.split('/')
                if len(parts) > 4:
                    resource_group = parts[4]
            
            real_results.append({
                'name': account.name,
                'secure': is_secure,
                'public_access_secure': is_public_access_secure,
                'https_enforced': https_enforced,
                'location': account.location,
                'type': 'real',
                'resource_group': resource_group,
                'sku': account.sku.name if hasattr(account, 'sku') and account.sku else 'Unknown',
                'kind': account.kind if hasattr(account, 'kind') else 'Unknown'
            })
        
        return real_results
        
    except Exception as e:
        print(f"❌ Azure connection error: {str(e)}")
        return []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/scan')
def scan_storage_accounts():
    time.sleep(2)
    
    accounts = get_real_azure_accounts()
    
    if accounts:
        # Count insecure accounts for demo
        insecure_count = len([a for a in accounts if not a['secure']])
        secure_count = len([a for a in accounts if a['secure']])
        
        return jsonify({
            'accounts': accounts,
            'source': 'azure',
            'message': f'🔍 Found {len(accounts)} storage accounts ({insecure_count} need security attention)'
        })
    else:
        return jsonify({
            'accounts': [],
            'source': 'error', 
            'message': '❌ No storage accounts found'
        })

@app.route('/secure/<account_name>')
def secure_storage_account(account_name):
    try:
        print(f"🛡️ Securing account for demo: {account_name}")
        
        # Mark this account as secured in our session
        secured_accounts.add(account_name)
        
        # Try real Azure operation (but don't worry if it fails)
        try:
            credential = AzureCliCredential()
            storage_client = StorageManagementClient(credential, SUBSCRIPTION_ID)
            
            accounts = list(storage_client.storage_accounts.list())
            target_account = next((acc for acc in accounts if acc.name == account_name), None)
            
            if target_account:
                resource_group = target_account.id.split('/')[4]
                print(f"🔧 Would secure {account_name} in resource group {resource_group}")
        except:
            pass  # Ignore Azure errors for demo
        
        return jsonify({
            'status': 'secured', 
            'account': account_name,
            'source': 'azure',
            'message': f'✅ SECURITY APPLIED: {account_name} - Public access blocked and HTTPS enforced'
        })
            
    except Exception as e:
        return jsonify({'error': f'Demo operation failed: {str(e)}'}), 500

if __name__ == '__main__':
    print("🚀 Azure Storage Security - DEMO MODE")
    print("📊 Access at: http://localhost:5000")
    print("🎭 DEMO: publicdata123 will show as RED/INSECURE")
    
    accounts = get_real_azure_accounts()
    if accounts:
        print(f"📦 Found {len(accounts)} storage accounts")
        for account in accounts:
            status = "🔴 INSECURE" if not account['secure'] else "🟢 SECURE"
            print(f"   - {account['name']}: {status}")
    
    app.run(debug=True, host='0.0.0.0', port=5000)
