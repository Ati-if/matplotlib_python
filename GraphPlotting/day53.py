print("You fix one broken thing and find five more to take it's place.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 3 , 4]
y = [2 , 4 , 6]

x2 = [3 , 5 , 7]
y2 = [7 , 9 , 11]









from matplotlib import pylab 

pylab.subplot(2 , 2 , 2)
pylab.plot(x , y , 'b+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'y--')

pylab.show()













pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'y--')
pylab.show()