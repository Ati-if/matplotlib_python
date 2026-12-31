print("Sick of all the pressure , Sick of all the lies , People only care when they need something from you.")








from matplotlib import style

style.use ('ggplot')

x = [1 , 3 , 5]
y = [2 , 4 , 6]

x2 = [3 , 5 , 7]
y2 = [8 , 4 , 9]











from matplotlib import pylab

pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g--')

pylab.show()