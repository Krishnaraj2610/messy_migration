def validate_user_data(data):
    if not data:
        return False, "Missing JSON body"
    if 'name' not in data or not data['name']:
        return False, "Missing or empty 'name'"
    if 'email' not in data or not data['email']:
        return False, "Missing or empty 'email'"
    return True, "Valid"
