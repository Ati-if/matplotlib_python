print("You can do anything you set your mind to,You can be anything you want to be,If you just believe in yourself and have faith in your abilities.")







from matplotlib import style

style.use ('ggplot')

x = [1 , 3 , 5]
y = [2 , 4 , 6]

x2 = [3 , 5 , 7]
y2 = [8 , 4 , 9]










import matplotlib.pyplot as plt

plt.bar(x , y , label = 'Bar 1' , color = 'Grey' , width = 0.5)
plt.bar(x2 , y2 , label = 'Bar 2' , color = 'White' , width = 0.5)
plt.xlabel('X-label')
plt.ylabel('Y-label')
plt.title('Bar Graph')

plt.show()













import matplotlib.pyplot as plt
import numpy as np

# Ensure x is a NumPy array (if not already defined as one)
x = np.array(x)

fig, axes = plt.subplots()
axes.set_xlabel('X-Label')
axes.set_ylabel('Y-Label')
axes.set_title('Title')
axes.plot(x, x ** 2, label='X-Squared')
axes.plot(x, x ** 3, label='X-Cubed')
axes.legend()

plt.show()














n  = np.array([0 , 1 , 2 , 3 , 4 , 5])
X , Y = np.meshgrid(n , n)
print(X)
print(Y)
n  = np.array([0 , 1 , 2 , 3 , 4 , 5])

fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
axes[0].plot(X , Y , marker = 'o')
axes[0].set_title('scatter plot')
axes[1].plot(X , Y ** 2 , marker = 'o')
axes[1].set_title('scatter plot')
axes[2].plot(X , Y ** 3 , marker = 'o')
axes[2].set_title('scatter plot')
axes[3].plot(X , Y ** 4 , marker = 'o')
axes[3].set_title('scatter plot')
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













#Draw a radar chart

fig , axes = plt.subplots(1 , 4  , figsize = (10 , 5))
ax = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8] , polar = True)
plt.show()











fig = plt.figure()
ax = fig.add_axes([0.1 , 0.1 , 0.8 , 0.8] , polar = True)
t = np.linspace(0 , 2 * np.pi , 100)
ax.plot(t , t * 5 , color = 'blue' , lw = 3)
plt.show()

















import numpy as np

#Draw a histogram
hist_data = np.random.randn(10000)
fig , axes = plt.subplots(1 , 2  , figsize = (10 , 5))
axes[0].set_title('Histogram')
axes[0].hist(n)
axes[1].set_title('Commulative Detailed Histogram')
axes[1].hist(n , cumulative = True , density = 1 , bins = 50)

plt.show()