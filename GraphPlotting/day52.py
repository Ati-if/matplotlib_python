print("You created this version of me , now you can't stand looking at it.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [1 , 3 , 5]

x2 = [5 , 7 , 9]
y2 = [9 , 11 , 13]











from matplotlib import pylab 

pylab.subplot(2 , 1 , 2)
pylab.plot(x , y , 'r--')

pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'g+-')

pylab.show()













pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'r+-')

pylab.show()















pylab.subplot(2 , 2 , 2)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'g--')

pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'b--')

pylab.show()