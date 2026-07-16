#!/usr/bin/python3
password= None
while password != 'myPassword1234':
	password=input('Enter your password.')
	if password != 'myPassword1234':
		print('Your password is incorrect.')
print('Your password is correct.')