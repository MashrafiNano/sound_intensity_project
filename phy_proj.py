import matplotlib.pyplot as codeworrier
import numpy as np
from datetime import datetime, timedelta
from mpl_toolkits.mplot3d import Axes3D

# Sound Intensity Data
sound_intensity = np.array([
    89, 83, 82, 84, 84, 81, 86, 84,
    87, 87, 88, 80, 74, 71, 72, 73, 80,
    73, 70, 70, 73, 70, 72, 70, 68, 71,
    69, 68, 71, 69, 68, 72, 74, 77, 76, 59,
    83, 80, 66, 61, 76, 76, 78, 82, 59, 61,
    59, 58, 61, 63
])

# এখানে একটি list comprehension use করেছি, then time টা কে string এ covert করে ৫ করে বাড়াচ্ছি।
start_time = datetime.strptime("11:35", "%H:%M")
xlabels = [(start_time + timedelta(minutes=5 * i)).strftime("%H:%M") for i in range(len(sound_intensity))]

# dotted liner জন্য code করেছি
codeworrier.figure(figsize=(12, 5))
codeworrier.plot(xlabels, sound_intensity, linestyle='dotted', marker='o', color='green',
                 markerfacecolor='red', markersize=10, markeredgewidth=1.2)
codeworrier.xlabel("Time", fontsize=16)
codeworrier.ylabel("Sound Intensity (dB)", fontsize=15)
codeworrier.title("Sound Intensity Measurement Over Time (Line)", fontsize=13, fontweight='bold')
codeworrier.xticks(rotation=45)
codeworrier.grid(True, linestyle='--', alpha=0.5)
codeworrier.tight_layout()
codeworrier.show()

# আমরা bar chart try করেছি
codeworrier.figure(figsize=(12, 5))
codeworrier.bar(xlabels, sound_intensity, color='teal', width=0.8)
codeworrier.xlabel("Time", fontsize=16)
codeworrier.ylabel("Sound Intensity (dB)", fontsize=15)
codeworrier.title("Sound Intensity Measurement Over Time (Bar)", fontsize=13, fontweight='bold')
codeworrier.xticks(rotation=45)
codeworrier.grid(True, linestyle='--', alpha=0.5)
codeworrier.tight_layout()
codeworrier.show()

# এরপর এই data গুলা pie chart তৈরি করবে
codeworrier.figure(figsize=(8, 8))
codeworrier.pie(sound_intensity, labels=xlabels, autopct='%1.1f%%', startangle=70,
                textprops={'fontsize': 8})
codeworrier.title("Sound Intensity Distribution (Pie Chart)", fontsize=13, fontweight='bold')
codeworrier.show()

# এটা দিয়ে আমারা 3d bar chart বানাবো
x = np.arange(len(sound_intensity))
y = np.zeros_like(x)
z = np.zeros_like(x)
dx = np.ones_like(x)
dy = np.ones_like(x)
dz = sound_intensity

fig = codeworrier.figure(figsize=(15, 8))
ax = fig.add_subplot(111, projection='3d')
ax.bar3d(x, y, z, dx, dy, dz, color='tomato', shade=True)
ax.set_xlabel('Y (Fixed)')
ax.set_ylabel('Sound Intensity (dB)')
ax.set_title('3D Sound Intensity Bar Chart')
ax.set_xticks(x[::3])
ax.set_xticklabels(xlabels[::3], rotation=50, ha='right')
codeworrier.tight_layout()
codeworrier.show()

# এখানে আমরা temp use করে scatter মানে dotted একটা কেসু try করেছি
np.random.seed(42)
temperature = np.random.uniform(26.0, 31.5, size=len(sound_intensity))

fig = codeworrier.figure(figsize=(10, 7))
ax = fig.add_subplot(111, projection='3d')
scatter = ax.scatter(x, sound_intensity, temperature, c=temperature, cmap='viridis', s=35)

ax.set_xlabel('Time Index')
ax.set_ylabel('Sound Intensity (dB)')
ax.set_zlabel('Temperature (°C)')
ax.set_title('3D Scatter: Sound Intensity vs Temperature Over Time')

# শেষে color bar এর জন্য
cbar = codeworrier.colorbar(scatter, ax=ax, pad=0.1)
cbar.set_label('Temperature (°C)')
codeworrier.tight_layout()
codeworrier.show()

## that's all from our side thank u......##

