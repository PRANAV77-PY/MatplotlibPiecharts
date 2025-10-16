import matplotlib.pyplot as plt
import numpy as np

x = np.array([35,25,25,15])
mylabels = np.array(['Apples','Orange','Peru','Dates'])
mycolors = np.array(['red','hotpink','y','#4BAF50'])

plt.pie(x,labels = mylabels,colors = mycolors)

plt.show()