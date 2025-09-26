class LoginSystem:
    def __init__(self):
        self.users = {}
        self.logged_users = set()
        self.mapping = {
   "a" : "i", "b" : "l", "c" : "q", "d" : "f", "e" : "z", "f" : "s",
   "g" : "a", "h" : "g", "i" : "e", "j" : "p", "k" : "w", "l" : "o",
   "m" : "v", "n" : "u", "o" : "b", "p" : "j", "q" : "k", "r" : "n",
   "s" : "x", "t" : "d", "u" : "h", "v" : "y", "w" : "t", "x" : "m",
   "y" : "r", "z" : "c"
}

    def encrypt(self, password: str) -> str:
        encrypted = "".join(self.mapping[i] for i in password if i in self.mapping)
        return encrypted
    def register(self, username, password):
        if username in self.users:
            return 'user already exists'
        else:
            self.users.update({username: self.encrypt(password)})
            return 'user registered successfully'

    def login(self, username, password):
        if username in self.users:
            if self.users.get(username) == self.encrypt(password):
                self.logged_users.add(username)
                return 'user logged in successfully'
            else:
                 return 'password doesn\'t match'
        else:
            return 'user isn\'t in the system'

    def sign_out(self, username):
        if username not in self.users:
            print('user is not in the system')
        elif username not in self.logged_users:
            print('user is not logged in')
        else:
            self.logged_users.remove(username)
            print('user signed out successfully')
