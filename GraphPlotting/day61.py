print("People only care when they need something from you.")








from matplotlib import style

style.use ('ggplot')

x = [2 , 4 , 6]
y = [3 , 5 , 7]

x2 = [4 , 9 , 8]
y2 = [9 , 5 , 2]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'r--')

pylab.show()











pylab.subplot(2 , 2 , 1)
pylab.plot(x  , y , 'r--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'b+-')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y--')

pylab.show()













import matplotlib.pyplot as plt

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













import matplotlib.pyplot as plt
import numpy as np

# Ensure x is a NumPy array (if not already defined as one)
x = np.array(x)

fig, axes = plt.subplots()
axes.set_xlabel('X-Label')
axes.set_ylabel('Y-Label')
axes.set_title('Title')
axes.plot(x, x ** 2, label='X-Squared')
axes.plot(x, x ** 3, label='X-Cubed')
axes.legend()

plt.show()