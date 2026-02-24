import random
question=[
    '1) 1+1=?',
    '2) 2+2=?',
    '3) 3+3=?'
]


options=[ ['a) 1',  'b) 2' , 'c) 3', 'd) 4'],
          ['a) 2' , 'b) 4' , 'c) 6' , 'd) 8'],
          ['a) 3' , 'b) 6' , 'c) 9' , 'd) 12']
]

answers=['b','b','b']

score=0
quiz_data=[]
for i in range(len(question)):
    quiz_data.append([question[i], options[i], answers[i]])

random.shuffle(quiz_data)


for item in quiz_data:
    print(item[0])
    
    for option in item[1]:
       print(option)

    user=input('select your option:')
    if user==item[2]:
        print('correct!\n')
        score+=1
    else:
        print('incorrect\n')

print('quiz completed')
print('score=',score ,'/', len(question))

percentage= (score/len(question))*100

print('percentage=',percentage,'%')

if percentage<=50:
    print('FAIL')

else:
    print('PASS')

            
