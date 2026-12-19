print("I don't chase people anymore , I don't  explain myself if you walk away , keep walking. ")








from matplotlib import style 

style.use ('ggplot')

x = [1 , 3 , 5]
y = [2 , 4 , 6]

x2 = [3 , 5 , 7]
y2 = [10 , 12 , 14]











from matplotlib import pylab 

pylab.subplot(2 , 2 , 4)
pylab.plot(x , y , 'y+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'g--')

pylab.show()











pylab.subplot(1 , 2 , 2)
pylab.plot(x , y , 'g+-')

pylab.subplot(2 , 2 , 1)
pylab.plot(y , x , 'r--')

pylab.show()













import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'red' , width = 1)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'violet' , width = 0.4)

plt.xlabel('Bar Number')
plt.ylabel('Bar Height')
plt.title('Bar Chart')

plt.legend()
plt.show()











import numpy as np

s = np.array([2 , 4 , 6])
plt.pie(s , labels = ['A' , 'B' , 'C'])
plt.show()













import matplotlib.pyplot as plt
import numpy as np

s = np.array([2, 3, 4])
cmap = plt.get_cmap("Set2")
colors = cmap(np.linspace(0.1, 0.8, len(s)))

plt.pie(s, labels=["A", "B", "C"], colors=colors)
plt.show()
print(s)















import matplotlib.pyplot as plt
import numpy as np

s = np.array([2, 3, 4])
custom_colors = ["#ff6b6b", "#4ecdc4", "#ffe66d"]

plt.pie(s, labels=["A", "B", "C"], colors=custom_colors)
plt.show()
print(s)





















n = np.array([0, 1, 2, 3, 4, 5])
X, Y = np.meshgrid(n, n)

fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
axes[0].plot(X , Y , marker = 'o')
axes[0].set_title('scatter plot')
axes[1].plot(X , Y ** 2 , marker = 'o')
axes[1].set_title('scatter plot')
axes[2].plot(X , Y ** 3 , marker = 'o')
axes[2].set_title('scatter plot')
axes[3].plot(X , Y ** 4 , marker = 'o')
axes[3].set_title('scatter plot')
fig.tight_layout()
plt.show()
