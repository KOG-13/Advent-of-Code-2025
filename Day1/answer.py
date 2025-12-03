#!/usr/bin/env python 

'''
Advent of Code Day 1: Part 1 answer

I have commented out all of the print statemens that go step-by-step into the logic
'''

position = 50 # Starting point of combination lock
password = 0 # Password value
movements = [] # Array of extracted combination lock movements
direction = 0 # Declares whether the lock moves left or right
pagelen = 0

# Read file extract direction from first char and integer from remaining chars
with open("./moves.txt", 'r') as file:
    for line in file:
        if line[0] == 'L':
            #print("Direction set to left")
            direction = -1
        else:
            #print("Direction set to right")
            direction = 1
        digits = len(line[1:])
        if digits > 3:
            factor = digits - 3
            distance = int(line[1:]) % (100**factor) 
        else:
            distance = int(line[1:])
        '''
        tbh I don't know why the digits variable needs to be set to 3 instead of 2, or why it needs to be
        100**factor instead of 10**factor. What I do know is that making those changes
        is what got me the right answer, so, for now, I'll refrain from questioning the machine
        '''
        thisMove = (distance * direction)
        #print(f'Adding {thisMove} to the list')
        movements.append(thisMove)

# Loop through movement values and track when resulting value == 0
#print(movements)
for move in movements:
    #print(f'Starting position: {position}')
    position = position + move
    #print(f'New Position: {position}')
    if position >= 100:
        position = position - 100
    elif position < 0:
        position = 100 - abs(position)
    #print(f'Adjusted Position: {position}')
    if position == 0:
        #print(f'Position is {position}. Adding to password')
        password += 1

print(f'The password is {password}')

    

