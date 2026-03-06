import numpy as np
import pandas as pd

# -----------------------------
# Disc Geometry Parameters
# -----------------------------
inner_radius = 50
outer_radius = 120
thickness = 20

radial_res = 40
angular_res = 120
thickness_res = 10

# -----------------------------
# Generate 3D Disc Points
# -----------------------------
r = np.linspace(inner_radius, outer_radius, radial_res)
theta = np.linspace(0, 2*np.pi, angular_res)
z = np.linspace(-thickness/2, thickness/2, thickness_res)

R, Theta, Z = np.meshgrid(r, theta, z)

X = R * np.cos(Theta)
Y = R * np.sin(Theta)

points = np.column_stack((X.flatten(), Y.flatten(), Z.flatten()))

# -----------------------------
# AI Predicted Temperature
# -----------------------------
ai_temp = 300 + 80*np.sin(points[:,0] / 30) + 40*(points[:,2] / thickness)

# -----------------------------
# ANSYS Simulated Temperature
# -----------------------------
ansys_temp = 300 + 85*np.sin(points[:,0] / 28) + 35*(points[:,2] / thickness)

# -----------------------------
# Create DataFrames
# -----------------------------
df_ai = pd.DataFrame({
    "NodeID": np.arange(1, len(points)+1),
    "x": points[:,0],
    "y": points[:,1],
    "z": points[:,2],
    "Temperature": ai_temp
})

df_ansys = pd.DataFrame({
    "NodeID": np.arange(1, len(points)+1),
    "x": points[:,0],
    "y": points[:,1],
    "z": points[:,2],
    "Temperature": ansys_temp
})

# -----------------------------
# Save Files
# -----------------------------
df_ai.to_csv("nodes_with_temp.csv", index=False)
df_ansys.to_csv("sample_ansys_contour.csv", index=False)

print("3D Brake Disc CSV files generated successfully.")
print("nodes_with_temp.csv")
print("sample_ansys_contour.csv")