# review for python chapters 3-5
# get user input for average and calculate the grade
average = float(input("Enter the average:"))
if average >= 90:
    letter_grade = 'A'
elif average >= 80:
    letter_grade = 'B'
elif average >= 70:
    letter_grade = 'C'
elif average >= 60: 
    letter_grade = 'D'
else: 
    letter_grade = 'F'
print(f'Your final grade is {letter_grade}')
# match case
loginstatus = 1
match loginstatus:
    case 1: print('Invalid user name')
    case 2: print('invalid password')
    case 3: print('successfully login')
    case _: print('invalid input')
# another way to write match case

match loginstatus:
    case 1|2: print('invalid user name/password')
    case loginstatus if loginstatus !=3: print('invalid input')
    case 3: print('successfully login')
# random number/character
import random
num1 = random.randint(1,10)
num2 = random.randrange(1,11)
print(f'Randomly generated numbers: {num1} {num2}')

ch = chr(random.randint(ord('a'), ord('z')))
print(f'the random characteris {ch}')

#check vowel
ch = input('enter a character: ')
if ch.upper() in 'AEIOU':
    print(f'{ch} is a vowel')
# count vowel
word = input('enter a word: ')
count = 0
for ch in word.strip(): 
    if ch.upper() in 'AEIOU':
        count += 1
print(f'there are {count} vowels in {word}')
#loops
#sentinel value controlled loop
SENTINEL = -99
total = 0
count = 0
num = float(input('enter a grade (or -99 to end):'))
while num != SENTINEL:
    if num >= 0 and num <= 100:
        total += num
        count += 1
    else:
        print('invalid grade, enter again')
    num = float(input('enter a grade (or -99 to end):'))

if count > 0:
    average = total / count
    print(f'the average is {average: .2f}')

# flag controlled loop 
matched = False
magic_number = random.randint(1,10)
while not matched: 
    guess_number = int(input('enter a number between 1-10:'))
    if guess_number == magic_number:
        print('congrats, you got it right')
    elif guess_number < magic_number:
        print('your number is too low')
    else:
        print('your number is too high')
if not matched: 
    print('you did not get it')