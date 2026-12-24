print("I am the monster you created.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [3 , 2 , 7]

x2 = [9 , 5 , 8]
y2 = [3 , 1 , 10]











from matplotlib import pylab

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 1 , 2)
pylab.plot(y , x , 'g+-')

pylab.show()











pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g--')

pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'b+-')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y--')

pylab.show()