alpha = ["A","B","C","D","E","F","G","H","I","J","K","L","M","N","O","P","Q","R","S","T","U","V","W","X","Y","Z"]

sentence = input("enter the sentence")

sentence = sentence.upper()

found = []

for ch in sentence:
    if ch in alpha and ch not in found:
        found.append(ch)


if len(found)==26:
    print("this sentence is a panagram") 
    
else:
    missing = [a for a in alpha if a not in found]
    print("missing letters:",",".join(missing))
    print("This sentence is not a panagram")



