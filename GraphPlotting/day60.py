print("Hum bhi apny shehzady hain , Hamain khawab waab nahi aty hain.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [3 , 5 , 7]

x2 = [9 , 6 , 5]
y2 = [1 , 8 , 10]











from matplotlib import pylab

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 3)
pylab.plot(y , x , 'g+-')

pylab.show()













pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g--')

pylab.show()