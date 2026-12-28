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