print("The monster isn't hiding anymore .")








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

pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'y--')

pylab.subplot(3 , 2 , 1)
pylab.plot(x , y , 'b--')

pylab.subplot(2 , 2 , 4)
pylab.plot(y , x , 'r+-')

pylab.show()












import matplotlib.pyplot as plt 

plt.subplot(2, 2, 1)
plt.plot(x, y, 'g+-')

plt.subplot(2, 2, 4)
plt.plot(y, x, 'y--')

plt.show()












plt.bar(x , y , color = 'g' , width = 0.5)
plt.bar(x2 , y2 , color = 'r' , width = 0.5)

plt.xlabel('Bar Number')
plt.ylabel('Values')
plt.title('Bar Plot')
plt.show()











import numpy as np 

s = np.array([2 , 3 , 4])
plt.pie(s , labels = ['A' , 'B' , 'C'] , startangle = 90 , shadow = True , explode = (0.1 , 0.1 , 0) , autopct = '%1.1f%%')

plt.title('Pie Chart')
plt.show()













from matplotlib import pyplot as plt 

fig = pylab.figure(figsize = (5 , 5))
ax = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8])
ax.bar(x , y , color = 'g' , width = 0.5)
ax.plot(x , y , color = 'r' , linewidth = 2 , marker = 'o' , markersize = 10)
ax.set_xlabel('Bar Number')
ax.set_ylabel('Values') 
ax.set_title('Bar and Line Plot')

plt.show()