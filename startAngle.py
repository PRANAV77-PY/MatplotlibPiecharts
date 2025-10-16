import matplotlib.pyplot as plt
import numpy as np

x = np.array([35,25,25,15])
mylabels = np.array(['Apples','Orange','Peru','dates'])

plt.pie(x,labels = mylabels,startangle = 180)

plt.show()