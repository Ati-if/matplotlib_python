print("If someone asked and really stayed , I might not hide it all this way.")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [3 , 5 , 7]

x2 = [8 , 9 , 3]
y2 = [9 , 11 , 13]











from matplotlib import pylab 

pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 2)
pylab.plot(y , x , 'r+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'y--')

pylab.show()












pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(y , x , 'b--')

pylab.subplot(2 , 2 , 1)
pylab.plot(x , y , 'r+-')

pylab.subplot(1 , 2 , 1)
pylab.plot(y , x , 'y--')

pylab.show()













import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'Red')
plt.bar(x2 , y2 , label = 'Bar2' , color = 'Black')
plt.xlabel('Bar Height')
plt.ylabel('Bar Number')
plt.title('Bar Graph')

plt.legend()
plt.show()















import numpy as np

s = np.array([2 , 4 , 6])
plt.pie(s , labels = ['A' , 'B' , 'C'])

plt.show()

















import matplotlib.pyplot as plt
import numpy as np

s = np.array([2, 3, 4])

custom_colors = ["#860505", "#085a55", "#534605"]

plt.pie(s, labels=["A", "B", "C"], colors=custom_colors)
plt.show()
print(s)




















pylab.subplot(2 , 2 , 2)
pylab.plot(x , y , 'g--')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x  , 'r+-')

pylab.show()















pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 3)
pylab.plot(y , x , 'y+-')

pylab.show()