import matplotlib.pyplot as plt
import numpy as np

x = np.array([35,25,25,15])
mylabels = np.array(['Apples','Orange','Peru','Dates'])
myexplode = np.array([0.1,0.1,0.1,0.1])

plt.pie(x,labels = mylabels,explode = myexplode,shadow = True)

plt.show()