import math
import random
import time
#from tkinter import *

import tkinter as tk

#datafile
#0 пусто, 1 непусто, 2 начало, 3 змейка 
names = list() # Пустой список
#grid = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]

grid = [[0,0,1,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
x_start = 0
y_start = 1

snake = list()
snake = [[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]]
for i in grid:
	print(i) 
#Начальная точка
#x_start = random.randint(0,3)
#y_start = random.randint(0,3)
print('Random x=',x_start,'Random y=',y_start)
snake[x_start][y_start] = 2
snake_parts = 1
#Остальные части змеи
#snake[random.randint(0,3)][random.randint(0,3)] =3 
snake[2][2] = 3

x_step = 0
y_step = 0
x_head = x_start
y_head = y_start

#объединяем карту со змеей
for i in range(len(grid)):
	for n in range(len(grid[i])):
		if grid[i][n] != 0:
			snake[i][n] = grid[i][n]

def paint_grid():
	for i in range(len(snake)):
		for n in range(len(snake[i])):
			if snake[i][n] == 0 :
				canvas.itemconfigure(grid_rectangle[i][n], fill="grey")
			elif snake[i][n] == 1 :
				canvas.itemconfigure(grid_rectangle[i][n], fill="green")
			elif snake[i][n] == 2 :
				canvas.itemconfigure(grid_rectangle[i][n], fill="orange")
			elif snake[i][n] == 3 :
				canvas.itemconfigure(grid_rectangle[i][n], fill="red")
			print('paint_grid1')



print('snake=',snake)
d = (1,2,3,4)
def refresh():
	return

def collision(x,y):
	if snake[x][y] == 1 and x_head == x and y_head == y:
		print('Игра окончена')
		print(x,y,x_head,y_head)
	return

def increase_parts(x,y):
	if snake[x][y] == 3 and x_head == x and y_head == y:
		print('Вы нашли бонус')
		print(x,y,x_head,y_head)
	return

def update_head(x,y):
	global x_head
	global y_head
	global x_step
	global y_step
	if x_step > 0 and x_head < 3 and x_head >= 0:
		if snake[x_head][y_head] != 1:
			snake[x_head][y_head] = 0
			x_head = x_head + x_step
	elif x_step < 0 and x_head <= 3 and x_head > 0:
		if snake[x_head][y_head] != 1:
			snake[x_head][y_head] = 0
			x_head = x_head + x_step

	if y_step > 0 and y_head < 3 and y_head >= 0:
		if snake[x_head][y_head] != 1:
			snake[x_head][y_head] = 0
			y_head = y_head + y_step
	elif y_step < 0 and y_head <= 3 and y_head > 0:
		if snake[x_head][y_head] != 1:
			snake[x_head][y_head] = 0
			y_head = y_head + y_step	

	print('x_head, y_head=',x_head,y_head)
	

def key_press(event):
	global x_step
	global y_step 
	if event.keysym == 'Up':
		print('UP is pressed')
		y_step = y_step - 1
		print('x_step,y_step=',x_step,y_step)
	elif event.keysym == 'Down':
		print('Down is pressed')
		y_step = y_step+ 1
		print('x_step,y_step=',x_step,y_step)
	elif event.keysym == 'Left':
		print('Left is pressed')
		x_step = x_step - 1
		print('x_step,y_step=',x_step,y_step)
	elif event.keysym == 'Right':
		print('Right is pressed')
		x_step = x_step + 1
		print('x_step,y_step=',x_step,y_step)
	elif event.keysym == 'Return':
		print('Enter is pressed')
	elif event.keysym == 'Escape':
		print('Esc is pressed')
	elif event.keysym == 'space':
		print('space is pressed')
	update_head(x_step,y_step)
	collision(x_head,y_head)
	root.after(250,paint_grid())
	canvas.itemconfigure(grid_rectangle[x_head][y_head], fill="orange")

	x_step = 0
	y_step = 0

	
#root window
root = tk.Tk()

#size
root.geometry('200x200')

canvas = tk.Canvas(root,width=300, height = 300)
##
canvas.create_rectangle(25,25,50,50, fill="grey", tags="grid00")
canvas.create_rectangle(50,25,75,50, fill="grey", tags="grid10")
canvas.create_rectangle(75,25,100,50, fill="grey", tags="grid20")
canvas.create_rectangle(100,25,125,50, fill="grey", tags="grid30")

canvas.create_rectangle(25,50,50,75, fill="grey", tags="grid01")
canvas.create_rectangle(50,50,75,75, fill="grey", tags="grid11")
canvas.create_rectangle(75,50,100,75, fill="grey", tags="grid21")
canvas.create_rectangle(100,50,125,75, fill="grey", tags="grid31")

canvas.create_rectangle(25,75,50,100, fill="grey", tags="grid02")
canvas.create_rectangle(50,75,75,100, fill="grey", tags="grid12")
canvas.create_rectangle(75,75,100,100, fill="grey", tags="grid22")
canvas.create_rectangle(100,75,125,100, fill="grey", tags="grid32")

canvas.create_rectangle(25,100,50,125, fill="grey", tags="grid03")
canvas.create_rectangle(50,100,75,125, fill="grey", tags="grid13")
canvas.create_rectangle(75,100,100,125, fill="grey", tags="grid23")
canvas.create_rectangle(100,100,125,125, fill="grey", tags="grid33")

grid_rectangle=[["grid00","grid01", "grid02","grid03"],["grid10","grid11", "grid12","grid13"],["grid20","grid21", "grid22","grid23"],["grid30","grid31", "grid32","grid33"]]
paint_grid()
canvas.pack()
#He
root.title("Hello!")


#loop
#root.bind("<Up>", press_up)
root.bind("<KeyPress>", key_press)

root.mainloop()


