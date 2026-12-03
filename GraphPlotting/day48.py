print("You can call me broken , You can call me cruel , You can call me anything you want.")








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

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y--')

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'b--')

pylab.subplot(2 , 2 , 3)
pylab.plot(y , x , 'r+-')

pylab.show()