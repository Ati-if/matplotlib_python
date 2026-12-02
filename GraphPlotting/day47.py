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
















pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'g+-')

pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'b--')

pylab.show()













pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'y--')

pylab.show()














pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'b--')

pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'r+-')

pylab.show()













import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar Graph' , color = 'g' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar Graph 2' , color = 'b' , width = 0.5)

plt.xlabel('Bar Number')
plt.ylabel('Values')
plt.title('Bar Graph')
plt.legend()
plt.show()












plt.bar(x , y , label = 'Bar1' , color = 'Red')
plt.bar(x2 , y2 , label = 'Bar2' , color = 'Black')

plt.xlabel('Bar Height')
plt.ylabel('Bar Number')
plt.title('Bar Graph')

plt.legend()
plt.show()