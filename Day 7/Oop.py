class User:

    def __init__(self, id, username, follower):
        self.id = id
        self.username = username
        self.follower = 0 | follower


user_1 = User("001", "Mehedy", 100)

print(user_1.follower)