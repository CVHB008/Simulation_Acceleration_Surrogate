🚀 AI for Simulation – AI Surrogate FEM Solver

AI-driven temperature field prediction using Deep Learning as a surrogate for traditional FEM simulations.

📌 Project Overview

This project aims to accelerate Finite Element Method (FEM) simulations by developing an AI surrogate model that predicts temperature fields directly from input parameters, reducing computational cost compared to traditional ANSYS simulations.

Instead of solving PDEs repeatedly using FEM, we train a deep learning model on simulation data and use it for instant predictions.

🏗️ System Architecture
CAD Model → ANSYS FEM Simulation → Export Temperature Field Data (CSV)
      ↓
Data Preprocessing (Python)
      ↓
Deep Learning Model Training (TensorFlow / PyTorch)
      ↓
AI Surrogate Model
      ↓
3D Temperature Field Visualization (PyVista + PyQt5)
🛠️ Tech Stack
🔹 Simulation & CAD

SolidWorks

AutoCAD

CATIA

ANSYS (FEM Analysis)

🔹 AI / Machine Learning

Python

TensorFlow / PyTorch

Scikit-learn

NumPy

Pandas

🔹 Mesh & Geometry Processing

PyVista

Gmsh

🔹 Visualization & GUI

PyVista

PyVistaQt

PyQt5

📂 Project Structure
AI_for_Simulation:

1. Data

      -> Extracted Coordinates from CAD file
   
      -> Exported ANSYS temperature data
   
      ->  & structured dataset

2. Model 

      -> Deep Learning Model trained and deployed.

3. Scripts 

      -> main.py
      -> extractor.py
      -> mapper.py
      -> visualizer.py

4. requirements.txt

5. README.md

⚙️ How It Works
1️⃣ FEM Simulation

Create geometry in CAD.

Run thermal simulation in ANSYS.

Export nodal temperature results as CSV.

2️⃣ Data Preprocessing

Clean missing values.

Normalize features.

Convert to structured 3D grid format.

3️⃣ AI Model Training

Input: Boundary conditions / simulation parameters

Output: Predicted temperature field

Model Type: Fully Connected NN / CNN (based on grid)

4️⃣ AI Prediction

Load trained model.

Provide new boundary conditions.

Instantly generate temperature field.

5️⃣ Visualization

Convert predictions to structured grid.

Render 3D contour using PyVista.

🚀 Installation
1️⃣ Clone the Repository
git clone https://github.com/CVHB008/AI_for_Simulation.git
cd AI_for_Simulation
2️⃣ Create Virtual Environment
python -m venv venv
venv\Scripts\activate
3️⃣ Install Dependencies
pip install -r requirements.txt
▶️ Running the Project
Train Model
python scripts/train_model.py
Predict Temperature Field
python scripts/predict.py
Launch 3D Visualizer
python visualizer/contour_visualizer.py
📊 Sample Output

3D Temperature Contour

Color-mapped surface

Interactive rotation and zoom

AI vs FEM comparison (optional)

🎯 Key Features

✅ AI-based FEM acceleration
✅ 3D interactive contour visualization
✅ Modular architecture
✅ Supports structured grid prediction
✅ Extendable to stress/structural fields

📈 Future Improvements

Add CNN-based 3D surrogate model

Integrate Physics-Informed Neural Networks (PINNs)

Web-based visualization dashboard

Real-time parameter slider control

Deploy as a desktop application
