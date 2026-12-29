print("Watch me win the war you try to start , No soft heart left in me now .")








from matplotlib import style 

style.use ('ggplot')

x = [1 , 3 , 5]
y = [2 , 4 , 6]

x2 = [7 , 9 , 11]
y2 = [10 , 13 , 12]











from matplotlib import pylab 

pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'r+-')

pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'g--')

pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'b+-')

pylab.legend()
pylab.show()











pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'r--')

pylab.show()