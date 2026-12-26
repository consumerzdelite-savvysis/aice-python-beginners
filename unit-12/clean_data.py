true_story = " The last day I spent with my dad. "

fictional_story = " AliCE iN wonDerLaNd is a book for childreN. "

My_Africa = " ***Africa was Doing wELL before THe EuroPEANS camE down hERe. AfricA WAs divided and was made to be a sOURce of raw MATErials. Africa was never a DARK place."

# Cleaning my data with .strip(), >lower(), .title(), and .replace()
print(true_story)
print(true_story.strip().title())

print(fictional_story)
print(fictional_story.strip().lower())

print(My_Africa)
print(My_Africa.strip().replace("***", "").title().replace("Africa", "The Continent"))
