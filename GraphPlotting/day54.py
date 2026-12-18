print("Respect isn't something I beg for now , It's something you eitheir give or you lose access to me.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [3 , 5 , 7]

x2 = [6 , 8 , 10]
y2 = [10 , 12 , 14]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r--')

pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'g+-')

pylab.show()













pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'y--')

pylab.show()











import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'red' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'black' , width = 1)
plt.xlabel('Bar Number')
plt.ylabel('Bar Height')
plt.title('Chart')
plt.legend()
plt.show()










