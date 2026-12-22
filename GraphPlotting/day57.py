print("When monster smile , Don't mistake it for anger , anger fades , this is something colder.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [1 , 3 , 5]

x2 = [3 , 5 , 7]
y2 = [7 , 9 , 8]











from matplotlib import pylab 

pylab.subplot(4 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'g--')

pylab.show()















import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'red' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'black' , width = 0.5)

plt.xlabel('Bar Number')
plt.ylabel('Bar Height')
plt.title('Bar Chart')

plt.legend()
plt.show()

















pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'y--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'r+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'b--')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'g+-')

pylab.show()













"""Drawing a subgraph"""
pylab.subplot(2 , 2 , 1) # The content of the brackets represent(rows , columns , indexes)
pylab.plot(x , y , 'r--') # The third parameter represent color and line style
pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g--')

pylab.show()















"""Drawing a subgraph"""
pylab.subplot(1 , 2 , 1) # The content of the brackets represent(rows , columns , indexes)
pylab.plot(x , y , 'r--') # The third parameter represent color and line style
pylab.subplot(2 , 1 , 2)
pylab.plot(y , x , 'g+-')

pylab.show()













pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'r--')
pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'g+-')
pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'g+-')


pylab.show()











from matplotlib import pyplot as plt
fig = pylab.figure()
axis = fig.add_axes([0.1, 0.1, 0.8, 0.8])    #control left , right , width , height of canvas(from 0 to 1)
axis.plot(x , y , 'b')
axis.set_xlabel('X-Label')
axis.set_ylabel('Y-Label')
axis.set_title('Title')

pylab.show()













fig , axes = plt.subplots(nrows = 3 , ncols = 4) #submap is of 3 rows and 4 columns
for ax in axes.flat:
    ax.plot(x , y , 'b')

plt.show()















fig , axes = plt.subplots(nrows = 3 , ncols = 4)

for ax in axes.flat:
    ax.set_title('Title')
    ax.plot(x , y , 'b')

plt.show()













#Draw a picture or graph inside another graph
fig = pylab.figure()
axis1 = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8])  #big axis
axis2 = fig.add_axes([0.2 , 0.5 , 0.3 , 0.4])  #small canvas
axis1.plot(x , y , 'b')
axis2.plot(y , x , 'r')


pylab.show()














fig = pylab.figure() #new graphic object
fig.add_subplot()

plt.plot(x , y , 'b')
plt.xlabel('X-Label')
plt.ylabel('Y-Label')
plt.title('Title')

pylab.show()














fig = pylab.figure(figsize = (16 , 9) , dpi = 200) #new graphic object
fig.add_subplot()

plt.plot(x , y , 'b')
pylab.show()