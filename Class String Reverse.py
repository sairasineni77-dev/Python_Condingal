class reverse:
    def __init__(self, s=""):
        self.s = s

    def get_reversed(self):
        return self.s[::-1]

user_word = input("Enter a word: ")
obj = reverse(user_word)
print("Reversed string:", obj.get_reversed())
