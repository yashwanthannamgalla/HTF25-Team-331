import json
import os
import random
from identity_access.auth_utils import hash_password, generate_token, verify_password
from identity_access.roles import check_access
from identity_access.encryption_helper import encrypt_file, decrypt_file

# Load users from JSON
with open("identity_access/users_db.json") as f:
    users_db = json.load(f)

# Simulate multiple files with AES keys
files = {}
for i in range(1, 4):
    files[f"file{i}"] = {
        "file_name": f"file_{i}.txt",
        "key": os.urandom(16)  # 16-byte AES key
    }

# Simple login function
def login(username):
    for user in users_db["users"]:
        if user["username"] == username:
            token = generate_token()
            print(f"{username} logged in ✅ Token: {token}")
            return user, token
    print(f"{username} not found ❌")
    return None, None

# Check access and decrypt file
def access_file(user, file_id):
    role = user["username"]  # Using username as role for simplicity
    if check_access(role, file_id):
        file_info = files[file_id]
        nonce, ciphertext, tag = encrypt_file(f"Content of {file_info['file_name']}", file_info["key"])
        plaintext = decrypt_file(nonce, ciphertext, tag, file_info["key"])
        print(f"{user['username']} ✅ Access granted to {file_id}: {plaintext}")
    else:
        print(f"{user['username']} ❌ Access denied to {file_id}")

# Demo flow
for username in ["owner", "user1", "user2", "user3", "user4"]:
    user, token = login(username)
    if user:
        for file_id in files.keys():
            access_file(user, file_id)
