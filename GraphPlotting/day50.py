print("When monster smile don't mistake it for anger, anger fades this is something colder.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 3 , 4]
y = [3 , 5 , 7]

x2 = [8 , 9 , 6]
y2 = [9 , 11 , 13]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y--')

pylab.show()











pylab.subplot(2 , 2 , 2)
pylab.plot(x , y , 'g+-')

pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'y+-')

pylab.subplot(3 , 2 , 1)
pylab.plot(x , y , 'b--')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'r--')

pylab.show()















import matplotlib.pyplot as plt 

plt.subplot(2, 2, 1)
plt.plot(x, y, 'g+-')

plt.subplot(2, 2, 4)
plt.plot(y, x, 'y--')

plt.show()
