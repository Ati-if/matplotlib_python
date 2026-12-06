print("Pushing everyone away is somehow keeping me safe")








from matplotlib import style 

style.use ('ggplot')

x = [2 , 4 , 6]
y = [4 , 8 , 10]

x2 = [1 , 3 , 5]
y2 = [5 , 7 , 9]











import matplotlib.pyplot as plt 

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