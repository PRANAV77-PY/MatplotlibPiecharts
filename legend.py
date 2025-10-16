import matplotlib.pyplot as plt
import numpy as np

x = np.array([35,25,25,15])
mylabels = np.array(['Apples','Orange','Peru','Dates'])

plt.pie(x,labels = mylabels)

plt.legend(title = 'Fruits Shop:-')
plt.show()