print("Pushing everyone away is somehow keeping me safe")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [4 , 8 , 10]

x2 = [1 , 3 , 5]
y2 = [5 , 7 , 9]











import matplotlib.pyplot as plt 
import numpy as np

plt.plot(x, y, label='Line 1')
plt.plot(x2, y2, label='Line 2')
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Simple Plot')
plt.legend()
plt.show()











import matplotlib.pyplot as plt 

plt.bar(x , y , label = 'Bar1' , color = 'r', width = 0.5)
plt.bar(x2 , y2 , label = 'Bar2' , color = 'b' , width = 0.3)
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Bar Plot')
plt.legend()
plt.show()











plt.scatter(x, y, label='Scatter 1', color='g', s=100)
plt.scatter(x2, y2, label='Scatter 2', color='m', s=100)
plt.xlabel('X-axis')    
plt.ylabel('Y-axis')
plt.title('Scatter Plot')
plt.legend()    
plt.show()













plt.pie(y, labels=x, autopct='%1.1f%%', startangle=90)
plt.title('Pie Chart')
plt.show()















plt.hist(y, bins=5, color='c', edgecolor='black')
plt.xlabel('Value') 
plt.ylabel('Frequency')
plt.title('Histogram')
plt.show()

















plt.stackplot(x, y, y2, labels=['Stack 1', 'Stack 2'], colors=['#ff9999','#66b3ff'])
plt.xlabel('X-axis')
plt.ylabel('Y-axis')
plt.title('Stack Plot')
plt.legend(loc='upper left')
plt.show()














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





















n  = np.array([0 , 1 , 2 , 3 , 4 , 5])

fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
axes[0].set_title('scatter plot')
axes[0].scatter(x , x + 1 * np.random.randn(len(x)))
axes[1].set_title('scatter plot')
axes[1].scatter(x , x + 2 * np.random.randn(len(x)))
axes[2].set_title('scatter plot')
axes[2].scatter(x , x + 3 * np.random.randn(len(x)))
axes[3].set_title('scatter plot')
axes[3].scatter(x , x + 4 * np.random.randn(len(x)))

plt.show()




















import numpy as np
x = np.array(x)
n  = np.array([0 , 1 , 2 , 3 , 4 , 5])

fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
axes[0].set_title('scatter plot')
axes[0].scatter(x , x + 1 * np.random.randn(len(x)))
axes[1].set_title('step')
axes[1].step(x , x + 2 * np.random.randn(len(x)))
axes[2].set_title('bar')
axes[2].bar(n , n * 2 , align = 'center' , width = 0.5 , alpha = 0.5)
axes[3].set_title('Fill_Between')
axes[3].fill_between(x , x ** 2 , x ** 3 , color = 'green'  , alpha = 0.5)

plt.show()










fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
ax = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8] , polar = True)


plt.show()