class UserService:
    def __init__(self):
        self.users = []
        self.next_id = 1

    def get_all_users(self):
        return self.users

    def create_user(self, data):
        user = {
            'id': self.next_id,
            'name': data['name'],
            'email': data['email']
        }
        self.users.append(user)
        self.next_id += 1
        return user

    def update_user(self, user_id, data):
        for user in self.users:
            if user['id'] == user_id:
                user['name'] = data['name']
                user['email'] = data['email']
                return user
        return None

    def delete_user(self, user_id):
        for user in self.users:
            if user['id'] == user_id:
                self.users.remove(user)
                return True
        return False
