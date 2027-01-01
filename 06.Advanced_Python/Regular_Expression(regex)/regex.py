# Regular expressions are patterns used to search, match, validate and manipulate strings.
'''
Function	Purpose
re.match()	Checks for a match at the beginning
re.search()	Searches anywhere
re.findall()	Finds all matches
re.sub()	Replaces matches
re.split()	Splits using a pattern
re.fullmatch()	Checks the entire string
'''

#Search word
import re
text = "Python is a powerful Language"

res = re.search("powerful",text)

if res:
    print("Found")

else:
    print("Not Found")








#Extract nums
text = "My marks are 80,75,90 and 65"
res = re.findall(r"\d+",text)

print(res)






#replace text

text = "I love Java"
res = re.sub("Java","python",text)
print(res)


'''

Symbol	Meaning
\d	Digit
\D	Non-digit
\w	Word character
\W	Non-word character
\s	Whitespace
.	Any character except newline by default
^	Beginning
$	End
+	One or more
*	Zero or more
?	Zero or one
{n}	Exactly n repetitions
[abc]	Any one of these characters
[^abc]	Any character except these

'''