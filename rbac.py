def check_access(user_role, metadata):
    return user_role in metadata.get("allowed_roles", [])
