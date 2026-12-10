placeholder="[name]"
with open("./names.txt") as f:
    names = f.readlines()
with open("./letter.txt") as f:
    letters = f.read()
    for name in names:
        stripped=name.strip()
        new_letter=letters.replace(placeholder,stripped)
        with open(f"./letter_for_{stripped}.txt","w") as f:
            f.write(new_letter)