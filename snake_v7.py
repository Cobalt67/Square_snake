import math
import random
import time
#from tkinter import *

import tkinter as tk
#The grid for snake
#0 empty, 1 not empty, 2 start, 3 Snake
snake = [[0,3,0,0,0,0],[0,0,3,3,1,0],[0,0,0,0,0,0],[0,1,0,0,0,0],[0,0,0,0,1,0],[0,0,0,0,0,0]]
snake_elements = list()

x_start = 0 
y_start = 1
x_head = x_start
y_head = y_start
snake_elements.insert(0,[x_start,y_start])
step_x = 0
step_y = 0


def step(new_x,new_y):
	global x_head
	global y_head
	global step_x
	global step_y
	#new_x = x_head
	#new_y = y_head
	global snake_elements
	global snake
	##start point
	
	print(snake_elements)
	#id x y
	if snake[new_x][new_y] == 3:#add to collection
		snake_elements.insert(0,[new_x,new_y])
		snake[new_x][new_y] = 3
		print(snake_elements)
		clear_x = snake_elements[len(snake_elements)-1][0]
		clear_y =snake_elements[len(snake_elements)-1][1]
		snake[clear_x][clear_y] = 0
		print(snake)
		#snake_elements[len(snake_elements)-1] = 0
		for i in reversed(range(len(snake_elements)-1)):
			snake_elements[i+1] = snake_elements[i]
			#+-
		x_head = x_head + step_x
		y_head = y_head + step_y	
		snake_elements[0]=[x_head,y_head]##step
		snake[x_head][y_head] = 3	
		print('add',snake_elements)
		print(snake)
	elif snake[new_x][new_y] != 3:
		#new_x = 1
		#new_y = 1
		# if no add element
		clear_x = snake_elements[len(snake_elements)-1][0]
		clear_y =snake_elements[len(snake_elements)-1][1]
		snake[clear_x][clear_y] = 0
		snake_elements[0]=[new_x,new_y]##step
		snake[new_x][new_y] = 3
		x_head = new_x
		y_head = new_y

		print('step',snake_elements)
		for i in reversed(range(len(snake_elements)-1)):
			snake_elements[i+1] = snake_elements[i]
#print(snake_elements)

#
def paint_grid():
	global canvas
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

def key_press(event):
	global step_x
	global step_y
	global x_head
	global y_head 
	step_x = 0
	step_y = 0
	if event.keysym == 'Up':
		print('UP is pressed')
		step_y = step_y - 1
		print('x_step,y_step=',step_x,step_y)
	elif event.keysym == 'Down':
		print('Down is pressed')
		step_y = step_y+ 1
		print('x_step,y_step=',step_x,step_y)
	elif event.keysym == 'Left':
		print('Left is pressed')
		step_x = step_x - 1
		print('x_step,y_step=',step_x,step_y)
	elif event.keysym == 'Right':
		print('Right is pressed')
		step_x = step_x + 1
		print('x_step,y_step=',step_x,step_y)
	elif event.keysym == 'Return':
		print('Enter is pressed')
	elif event.keysym == 'Escape':
		print('Esc is pressed')
	elif event.keysym == 'space':
		print('space is pressed')
	#update_head(x_step,y_step)
	#collision(x_head,y_head)
	#update_snake_elements()
	x_head = x_head + step_x
	y_head = y_head + step_y
	step(x_head,y_head)
	root.after(250,paint_grid())
	canvas.itemconfigure(grid_rectangle[x_head][y_head], fill="orange")





print(snake)

#root window
root = tk.Tk()

#size
root.geometry('500x500')

canvas = tk.Canvas(root,width=500, height = 500)
##
canvas.create_rectangle(25,25,50,50, fill="grey", tags="grid00")
canvas.create_rectangle(50,25,75,50, fill="grey", tags="grid10")
canvas.create_rectangle(75,25,100,50, fill="grey", tags="grid20")
canvas.create_rectangle(100,25,125,50, fill="grey", tags="grid30")
canvas.create_rectangle(125,25,150,50, fill="grey", tags="grid40")
canvas.create_rectangle(150,25,175,50, fill="grey", tags="grid50")

canvas.create_rectangle(25,50,50,75, fill="grey", tags="grid01")
canvas.create_rectangle(50,50,75,75, fill="grey", tags="grid11")
canvas.create_rectangle(75,50,100,75, fill="grey", tags="grid21")
canvas.create_rectangle(100,50,125,75, fill="grey", tags="grid31")
canvas.create_rectangle(125,50,150,75, fill="grey", tags="grid41")
canvas.create_rectangle(150,50,175,75, fill="grey", tags="grid51")

canvas.create_rectangle(25,75,50,100, fill="grey", tags="grid02")
canvas.create_rectangle(50,75,75,100, fill="grey", tags="grid12")
canvas.create_rectangle(75,75,100,100, fill="grey", tags="grid22")
canvas.create_rectangle(100,75,125,100, fill="grey", tags="grid32")
canvas.create_rectangle(125,75,150,100, fill="grey", tags="grid42")
canvas.create_rectangle(150,75,175,100, fill="grey", tags="grid52")

canvas.create_rectangle(25,100,50,125, fill="grey", tags="grid03")
canvas.create_rectangle(50,100,75,125, fill="grey", tags="grid13")
canvas.create_rectangle(75,100,100,125, fill="grey", tags="grid23")
canvas.create_rectangle(100,100,125,125, fill="grey", tags="grid33")
canvas.create_rectangle(125,100,150,125, fill="grey", tags="grid43")
canvas.create_rectangle(150,100,175,125, fill="grey", tags="grid53")

canvas.create_rectangle(25,125,50,150, fill="grey", tags="grid04")
canvas.create_rectangle(50,125,75,150, fill="grey", tags="grid14")
canvas.create_rectangle(75,125,100,150, fill="grey", tags="grid24")
canvas.create_rectangle(100,125,125,150, fill="grey", tags="grid34")
canvas.create_rectangle(125,125,150,150, fill="grey", tags="grid44")
canvas.create_rectangle(150,125,175,150, fill="grey", tags="grid54")

canvas.create_rectangle(25,150,50,175, fill="grey", tags="grid05")
canvas.create_rectangle(50,150,75,175, fill="grey", tags="grid15")
canvas.create_rectangle(75,150,100,175, fill="grey", tags="grid25")
canvas.create_rectangle(100,150,125,175, fill="grey", tags="grid35")
canvas.create_rectangle(125,150,150,175, fill="grey", tags="grid45")
canvas.create_rectangle(150,150,175,175, fill="grey", tags="grid55")


grid_rectangle=[["grid00","grid01", "grid02","grid03","grid04","grid05"],["grid10","grid11", "grid12","grid13","grid14","grid15"],["grid20","grid21", "grid22","grid23","grid24","grid25"],["grid30","grid31", "grid32","grid33","grid34","grid35"],["grid40","grid41", "grid42","grid43","grid44","grid45"],["grid50","grid51", "grid52","grid53","grid54","grid55"]]

canvas.pack()
paint_grid()
#He
root.title("Hello!")


#loop
#root.bind("<Up>", press_up)
root.bind("<KeyPress>", key_press)

root.mainloop()
