class User:

    def __init__(self, id, username):
        self.id = id
        self.username = username
        self.follower = 0
        self.following = 0

    def follow(self, user):
        user.follower += 1
        self.following += 1


user_1 = User("001", "Mehedy")
user_2 = User("002", "Tasfiah")

user_1.follow(user_2)

print("user-1",user_1.follower)
print("user-1",user_1.following)
print("user-2",user_2.follower)
print("user-2",user_2.following)
