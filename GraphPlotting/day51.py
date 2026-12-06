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