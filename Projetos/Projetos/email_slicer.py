#Email Slicer

email = input('Enter your e-mail: ')

#here, the .index methods find the '@' position in the email string#
index = email.index('@')

#here, username receives everything before '@'/[:index] means “take from the beginning of the string to before the stored index”
username = email[:index]
domain = email[index + 1:]

print(f'Your username is {username} and your domain is {domain}')