s = "Python is a programming language"
a = s.split()

longest = max(a, key=len)

print("Longest word =", longest)
