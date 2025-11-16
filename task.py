name= input('Enter your full name:')
result = name.lower().strip()# or result = name.lower() # result1= result.strip() # fresult= result1.split()
final_result = result.split()
print('_'.join(final_result)) 



full_name = '    Laxman  kc    '.lower().strip()
step = full_name.split()
print('_'.join(step))



# challenge-2

password = 'sabin'.lower()
r2 = password.maketrans('sabin', '@3!0$')
print(password.translate(r2)+'0##9')

email_address= 'laxman.kc123@gmail.com  '
step = email_address.strip().replace('.', '')
step1 = step[0:11]# step[:step.find(''@)]
print(step1)

# challenge-3

phone_number ='+977 9849-241-233'
s1=phone_number.replace(' ','').replace('-', '')
print(s1)

name = 'johN cENa'
s1= name.lower().title()
print(s1)