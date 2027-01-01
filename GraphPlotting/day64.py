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