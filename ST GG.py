#string
string_single_quotes = 'welcome'
print(string_single_quotes)
string_double_quotes = "hello world"
print(string_double_quotes)
print(string_single_quotes, type(string_single_quotes))
print(string_double_quotes, type(string_double_quotes))
print("____________")
#to use multiple lines in single line
print("to use multiple lines in single line :")
print('''hi im abdul
im from uk''')

a='hello'
b="world"
c='''life is a beautiful ride'''
d="""hi iam abdul 
iam from uk"""
print(a,type(a))
print(b,type(b))
print(c,type(c))
print(d,type(d))

print("________")

txt1= "my name is {fname}, I'm {age}" .format (fname="Desigan", age = 36)
print(txt1)
print()

#using index value
txt2="my name is {0}, I'm {1}".format ("sherif",36)
print(txt2)
print()

#usng empty
txt3="my name is {}, I'm{}".format ("yashas",36)
print (txt3)
print()

# by assigning values
name="Abdul"
age=21
txt4= f'my name is {name},I am {age}'
print(txt4)

string_single_quotes= 'hello world'

multiline_string_singlez_quotes='''smile in the mirror
do that every morning,and you'll start to see a big difference in your life.'''

multiline_string_double_quotes="""the day will be what you make it so 
rise, like the sun, and burn."""
# string length
print(len(string_single_quotes))
print(len(multiline_string_singlez_quotes))

#check string is present or not

print("day"in multiline_string_double_quotes)
print("Day"in multiline_string_double_quotes)
print("when"not in multiline_string_double_quotes)

#converstion
#1.uppercase
value= "Hello, World!"
print(value.lower())
#2.lowercase
value = "HELLO, WORLD!"
print(value.lower())

#remove whitespace:- remove any whitespace from the beginning or the end
rm_whitespace = "smile in the mirror."
print(rm_whitespace.strip())

#replace:replace a string with another string
value = "HELLO, WORLD!"
print(value.replace("HELLO", "Welcome"))

#capitalize:
print("hEllo world".capitalize())
#titel(): returns a version of the string where
#each world starts with an uppercase character and the rest are lowercase.
print("hello world".title())

#split: where the text between the specified separator become the list
a= ("Hellow, world!")
#print (a.split(","))
print(a.split("w"))

#string concatenation
first ="hello"
second ="my name is "
thrid ="mr abdul rahman khan"
final = first + second + thrid
print (final)

value = "Hello"
print(value * 3)

#slicing
b = "Hello, World"
print(b[2:5])
#slice fromn the start
print(b[:5])
#slice to end :
print(b[2:])

 #slicing using negative indices

text = "HELLO Python!"
print(text[-6:])
print(text[-7])
print(text[-14:-8])

s = "hello world"
print(s.split())# output: ["hello","world"]

#strip(),#lstip(),rstrip(): Returns a copy of the string with leading and

S = " hello world "
print(s.strip()) # output:"hello world"

#The swapcase() method swaps the case of each letter in the string.
# Lowercase letters become uppercase,and uppercase letter become lowercase.
text1= "Hello world"
text2= "PYTHON is fun"
print(text2.swapcase()) # output:hEllo wORLD
print(text2.swapcase()) # output:python is fun
