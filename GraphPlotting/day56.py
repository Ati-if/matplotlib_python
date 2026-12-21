print("I thought if I could fix the outside , everything inside will follow.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [1 , 3 , 5]

x2 = [5 , 7 , 9]
y2 = [10 , 12 , 14]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y--')

pylab.show()











pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'g--')

pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'y+-')


pylab.show()














import matplotlib.pyplot as plt 
plt.bar(x , y , label = 'Bar1' , color = 'red' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'blue' , width = 0.5)
plt.xlabel('Bar Number')
plt.ylabel('Bar Height')
plt.title('Bar Chart')

plt.show()















from matplotlib import pylab 

pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(2 , 1 , 2)
pylab.plot(y , x , 'y--')

pylab.show()