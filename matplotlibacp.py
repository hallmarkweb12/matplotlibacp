import matplotlib.pyplot as plt
days = ["Monday","Tuesday","Wednesday","Thursday","Friday","Saturday","Sunday"]
views = [19,11,9,29,8,7,11]
plt.plot(days,views)
plt.title("Video Analyser graph")
plt.xlabel("Days of the week")
plt.ylabel("Number of views")
plt.grid(True)
plt.show()

#CUSTOM LINE GRAPH
plt.plot(days,views,color = "purple",marker = "o",linestyle = "dashed",linewidth=2)
plt.show()

#BAR CHART
plt.bar(days,views,color="yellow")
plt.title("View Bar chart")
plt.xlabel("Days")
plt.ylabel("Views")
plt.grid(True,axis="y")
plt.show()