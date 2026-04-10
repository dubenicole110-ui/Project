words='''
beautiful is better than ugly.
explicit is better than implicit.
simple is better than complex.
complex is better than complex.

'''
for vowel in words:
    if vowel not in'aeiou':
        print(vowel,end='')

# the sum of 2 digit_numbers
numbers=[20,30,66,82,90]
total=0
print(numbers)
for number in numbers:
    total=total+number
    # print(f"the number is{total}")
print(f"finale result is:{total}") 


password=
guess=
while guess!=password:
     guess=int(input("guess the number1-10:"))
     if guess < password:
         print('too low')
elif guess>password:
print("too high")    
else:
    print('you got it')

