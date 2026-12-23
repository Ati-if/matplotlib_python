print("I stopped expecting loyalty , I stopped asking to be understood.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 5]
y = [3 , 1 , 7]

x2 = [3 , 5 , 7]
y2 = [9 , 6 , 4]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 2)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'r--')

pylab.show()











pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(y , x , 'r--')

pylab.show()











import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar 1' , color = 'Grey' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar 2' , color = 'Black' , width = 0.5)

plt.xlabel('Bar Number')
plt.ylabel('Bar Height')
plt.title('Bar Chart')

plt.legend()
plt.show()













import numpy as np 

s = np.array([2 , 4 , 6])
plt.pie(s , labels = ['A' , 'B' , 'C'])

plt.show()
print(s)













pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(x , y , 'b+-')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'y+-')

pylab.show()















"""Drawing a subgraph"""
pylab.subplot(1 , 2 , 1) # The content of the brackets represent(rows , columns , indexes)
pylab.plot(x , y , 'r--') # The third parameter represent color and line style
pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'g+-')

pylab.show()



















pylab.subplot(1 , 2 , 1)
pylab.plot(x , y , 'r--')
pylab.subplot(1 , 2 , 2)
pylab.plot(y , x , 'g+-')
pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'g+-')

pylab.show()














fig , axes = plt.subplots(nrows = 3 , ncols = 4) #submap is of 3 rows and 4 columns
for ax in axes.flat:
    ax.plot(x , y , 'b')

plt.show()