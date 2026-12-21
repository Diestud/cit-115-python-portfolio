# CIT-115 Python Programming - Chapter 8 String Manipulation Demo
# Author: Diego Aguasvivas

sQuote = "Python is a great programming language"
sQuote2 = "Python"
sQuote3 = "-->Python<--"

print("1. Slice [2:]:", sQuote[2:])
print("2. Slice [2:5]:", sQuote[2:5])
print("3. isupper():", sQuote.isupper())
print("4. len():", len(sQuote))
print("5. upper():", sQuote.upper())
print("6. lower():", sQuote.lower())
print("7. index('great'):", sQuote.index("great"))
print("8. Slice [:]:", sQuote[:])
print("9. find('Dan'):", sQuote.find("Dan"))
print("10. == 'Brian':", sQuote == "Brian")
print("11. replace('a', '@'):", sQuote.replace("a", "@"))
print("12. == 'Python':", sQuote == "Python")
print("13. lower().endswith('Age'):", sQuote.lower().endswith("Age"))
print("14. Slice [:8]:", sQuote[:8])
print("15. rfind('a'):", sQuote.rfind("a"))
print("16. Reverse [::-1]:", sQuote2[::-1])
print("17. Concatenation:", sQuote2 + " is awesome!")
print("18. Slice [2:]:", sQuote2[2:])
print("19. Slice [2:4]:", sQuote2[2:4])
print("20. strip('-'):", sQuote3.strip("-"))
