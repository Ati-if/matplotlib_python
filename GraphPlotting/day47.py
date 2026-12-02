print("You taught me the world survives , now watch me play the game.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 3 , 4]
y = [3 , 5 , 7]

x2 = [8 , 9 , 3]
y2 = [9 , 11 , 13]













from matplotlib import pylab 

pylab.plot(x, y, label='Line 1')
pylab.plot(x2, y2, label='Line 2')
pylab.legend()
pylab.show()