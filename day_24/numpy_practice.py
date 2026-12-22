import numpy as np

#making arrays
one_dimensional_list = [0,6,7]
two_dimensional_list = [[6,8,5],[4,9,2],[1,1,1]]
one_array = np.array(one_dimensional_list)
two_array = np.array(two_dimensional_list)
print(f'1D shape: {one_array.shape}')
print(f'1D size: {one_array.size}')
print(f'1D type: {one_array.dtype}')
print(f'2D shape: {two_array.shape}')
print(f'2D size: {two_array.size}')
print(f'2D type: {two_array.dtype}')
#maths
print(f'one_array undergoing addition and multiplication: {(one_array + 2) * 2}')
print(f'two_dimensional_list multiplied by 2: {two_dimensional_list * 2}')
#slicing 2d array 
print(f'2D first row: {two_array[0]}')
print(f'2D first column: {two_array[:,0]}')
print(f'2D bottom right 2x2 corner: {two_array[1:3,1:3]}')

#changing a value
two_array[1,1] = 100
print(f'2D middle value changed to 100: {two_array}')

#building and reshaping
two_zeros = np.zeros((2,3),dtype=int,order='C')
reshape_two_zeros = two_zeros.reshape(3,2)
print(f'2D_zeros: {two_zeros}')
print(f'reshape_2D_zeros: {reshape_two_zeros}')
print(f'one_array duplicate joined: {np.hstack((one_array, one_array))}')
#min and max
#Print the biggest value in each column of your 2D array, then the smallest value in each row.
print(f'Largest value in each column of 2D: {np.max(two_array, axis=0)}')
print(f'Smallest value in each row of 2D: {np.min(two_array, axis=1)}')
#random
#Roll a dice 5 times
dice_roll = np.random.randint(1,7,size=5)
print(f'Dice roll: {dice_roll}')