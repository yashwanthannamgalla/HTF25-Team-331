roles = {
    "owner": ["all_files"],
    "user1": ["file1", "file2"],
    "user2": ["file2", "file3"],
    "user3": ["file1"],
    "user4": ["file3"]
}

def check_access(role, file_id):
    if role not in roles:
        return False
    return file_id in roles[role] or "all_files" in roles[role]
