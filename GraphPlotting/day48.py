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












import matplotlib.pyplot as plt 

plt.subplot(2 , 2 , 1)
plt.plot(x , y , 'g+-')

plt.subplot(2 , 2 , 4)
plt.plot(y , x , 'y--')

plt.show()











plt.subplot(2 , 2 , 2)
plt.plot(x , y , 'g+-')

plt.subplot(2 , 2 , 4)
plt.plot(y , x , 'y--')

plt.subplot(2 , 2 , 1)
plt.plot(x , y , 'b--')

plt.subplot(2 , 2 , 3)
plt.plot(y , x , 'r+-')

plt.show()












import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'r' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'g' , width = 1)

plt.xlabel('Bar Number')
plt.ylabel('Values')
plt.title('Bar Plot')
plt.legend()

plt.show()











import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar Graph' , color = 'g' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar Graph 2' , color = 'b' , width = 0.5)

plt.xlabel('Bar Number')
plt.ylabel('Values')
plt.title('Bar Graph')
plt.legend()
plt.show()




















from matplotlib import pylab 

pylab.plot(x, y, label='Line 1')
pylab.plot(x2, y2, label='Line 2')
pylab.legend()
pylab.show()












import numpy as np
s = np.array([2 , 3 , 4])
plt.pie(s , labels = ['A' , 'B' , 'C'])
plt.show()
print(s)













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

pylab.show()















fig = pylab.figure()

axis1 = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8])
axis2 = fig.add_axes([0.2 , 0.5 , 0.4 , 0.3])

axis1.plot(x , y , 'g+-')
axis2.plot(y , x , 'y--')

pylab.show()