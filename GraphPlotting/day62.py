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











import matplotlib.pyplot as plt

plt.bar(x , y , label = 'Bar 1' , color = 'Grey' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar 2' , color = 'White' , width = 0.5)
plt.xlabel('X-label')
plt.ylabel('Y-label')
plt.title('Bar Graph')

plt.show()