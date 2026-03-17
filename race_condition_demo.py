import threading
import time

# Shared global variables
a=1
b=2
c=3

def calc_1():
	global a
	global b
	global c

	a=2
	#Forces a context switch, giving other threads a chance to run
	time.sleep(0) 

	b=8
	time.sleep(0)

	# Race Condition: 'a' or 'b' might have been changed by another thread
	c=a+b

	# This will fail when threads overlap
	assert c == 10

def calc_2():
	global a
	global b
	global c

	a=3
	time.sleep(0)

	b=7
	time.sleep(0)

	c=a+b

	assert c == 10

def calc_3():

	global a
	global b
	global c

	a=4
	time.sleep(0)

	b=6
	time.sleep(0)

	c=a+b

	assert c == 10


while True:

	# Creating three threads that all manipulate the same global variables
	th1 = threading.Thread(target=calc_1)
	th2 = threading.Thread(target=calc_2)
	th3 = threading.Thread(target=calc_3)

	th1.start()
	th2.start()
	th3.start()

	# Wait for all threads to finish before the next loop iteration
	th1.join()
	th2.join()
	th3.join()

