vowels = "aeiouAEIOU"
num_vowels = 0
num_lines = 0
num_words = 0

with open("myfile.txt", "r") as f:
    for line in f:
        num_lines += 1
        num_words += len(line.split())
        for ch in line:
            if ch in vowels:
                num_vowels += 1

print("Vowels:", num_vowels)
print("Lines:", num_lines)
print("Words:", num_words)
