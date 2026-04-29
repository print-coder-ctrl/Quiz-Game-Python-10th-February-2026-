#This a Quiz Game in Python!
print('Welcome to all!😁')
print('This a simple quiz game on computers and coding.👨🏼‍💻📝')
print('There will be 5 questions. For each question, choose the correct answer from the options provided. Good luck!😃')
print('--------------------------------------------------------------------')

score = 0

#Question 1
print('1. What does CPU stand for?')
print('a) Central Processing Unit')
print('b) Central Process Uniform')
print('c) Command Power Unit')
print('d) Nothing from the top')

answer1 = input('Enter your answer here: ')

if answer1 == 'a':
    print('Correct answer!🎉 Congratulations!')
    score += 1
else:  
    print('Wrong answer!😞 The correct answer is a) Central Processing Unit.')
print('--------------------------------------------------------------------')

#Question 2
print('2. What does ROM stand for?')
print('a) Read Official\'s Mind')
print('b) Read Only Memory')
print('c) Random Operating Memory')
print('d) Nothing from the top')

answer2 = input('Enter your answer here: ')

if answer2 == 'b':
    print('Correct answer!🎉 Congratulations!')
    score += 1
else:  
    print('Wrong answer!😞 The correct answer is b) Read Only Memory.')
print('--------------------------------------------------------------------')

#Question 3
print('3. What does RAM stand for?')
print('a) Random Access Memory')
print('b) Read Access Memory')
print('c) Random Access Machine')
print('d) Nothing from the top')

answer3 = input('Enter your answer here: ')

if answer3 == 'a':
    print('Correct answer!🎉 Congratulations!')
    score += 1
else:  
    print('Wrong answer!😞 The correct answer is a) Random Access Memory.')
print('--------------------------------------------------------------------')

#Question 4
print('4. Why do we need Python?')
print('a) To anylize data')
print('b) To calculate ')
print('c) To learn science')
print('d) Both a and b')

answer4 = input('Enter your answer here: ')

if answer4 == 'd':
    print('Correct answer!🎉 Congratulations!')
    score += 1
else:
    print('Wrong answer!😞 The correct answer is d) Both a and b.')
print('--------------------------------------------------------------------')

#Question 5
print('5. Which languages do we use to create websites?')
print('a) C++ and C#')
print('b) Python and Java')
print('c) HTML and CSS')
print('d) AI, ML, DL and Data Science')

answer5 = input('Enter your answer here: ')

if answer5 == 'c':
    print('Correct answer!🎉 Congratulations!')
    score += 1
else:  
    print('Wrong answer!😞 The correct answer is c) HTML and CSS.')
print('--------------------------------------------------------------------')

#Final score
print('Your quiz is finished!')
print('Your final score is: ' + str(score) + ' out of 5.')