#string methods
sentence= "welcome to my world!"

#len
print(len(sentence))

#lower
print(sentence.lower())

#upper
print(sentence.upper())

#capitalize
print(sentence.capitalize())

#title
print(sentence.title())

#strip
print(sentence.strip("w")) #default: whitespace

#split
print(sentence.split(" ")) #splits the string at the specified separator

#replace
print(sentence.replace("welcome","hello")) #old_value, new_value

#find
print(sentence.find("world")) #returns the index of the first occurrence of the specified value

#startswith
print(sentence.startswith("welcome")) #returns True if the string starts with the specified value

#endswith
print(sentence.endswith("world!")) #returns True if the string ends with the specified value

