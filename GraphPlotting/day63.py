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











import matplotlib.pyplot as plt
import numpy as np

x = np.array(x)

fig , axes = plt.subplots()

axes.set_xlabel('X-label')
axes.set_ylabel('Y-label')
axes.set_title('Title')

axes.plot(x , x ** 2 , label = 'X-Squared')
axes.plot(x , x ** 3 , label = 'X-Cubed')

axes.legend()
plt.show()














fig ,  axes = plt.subplots(dpi = 150)
axes.plot(x , x + 1 , color = 'blue' , linewidth = 2)
axes.plot(x , x + 2 , color = 'green' , linewidth = 2)
axes.plot(x , x + 3 , color = 'red' , linewidth = 2)
axes.plot(x , x + 4 , color = 'orange' , linewidth = 2)
plt.show()