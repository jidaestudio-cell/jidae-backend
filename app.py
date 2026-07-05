import os
from flask import Flask, jsonify
from flask_cors import CORS
from supabase import create_client, Client
from dotenv import load_dotenv

# 1. Force load the .env file, overriding any ghost cache
load_dotenv(override=True)

# 2. Setup the server
app = Flask(__name__)
CORS(app)

# 3. Connect to the database vault
url = os.environ.get("SUPABASE_URL")
key = os.environ.get("SUPABASE_KEY")
supabase: Client = create_client(url, key)

# 4. Define the routes
@app.route('/', methods=['GET'])
def home():
    return jsonify({"status": "Online", "message": "JiDae Engine is active."}), 200

@app.route('/api/products', methods=['GET'])
def get_products():
    """Fetch the master inventory from the JiDae Supabase Vault."""
    try:
        response = supabase.table('products').select('*').execute()
        return jsonify({
            "status": "Success", 
            "count": len(response.data), 
            "data": response.data
        }), 200
    except Exception as e:
        return jsonify({"status": "Error", "message": str(e)}), 500

if __name__ == '__main__':
    app.run(debug=True, port=5000)