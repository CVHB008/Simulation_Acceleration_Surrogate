import sys
import os
import numpy as np
import pandas as pd
import pyvista as pv
from pyvistaqt import QtInteractor
from visualizer import ThermalVisualizer as visualize

from PyQt5.QtWidgets import (
    QApplication, QMainWindow, QWidget,
    QHBoxLayout, QVBoxLayout, QPushButton,
    QFileDialog, QMessageBox
)


class MainWindow(QMainWindow):
    def __init__(self):
        super().__init__()

        self.setWindowTitle("AI Surrogate FEM Deployment")
        self.setGeometry(100, 100, 1300, 800)

        self.step_file_path = None
        self.ansys_csv_path = None

        # Main Layout
        self.central_widget = QWidget()
        self.setCentralWidget(self.central_widget)
        self.main_layout = QHBoxLayout(self.central_widget)

        # LEFT PANEL
        self.left_layout = QVBoxLayout()

        self.btn_step = QPushButton("Load STEP File")
        self.btn_step.clicked.connect(self.load_step)

        self.btn_ansys = QPushButton("Load ANSYS CSV")
        self.btn_ansys.clicked.connect(self.load_ansys)

        self.btn_visualize = QPushButton("Visualize")
        self.btn_visualize.clicked.connect(visualize)

        self.left_layout.addWidget(self.btn_step)
        self.left_layout.addWidget(self.btn_ansys)
        self.left_layout.addWidget(self.btn_visualize)
        self.left_layout.addStretch()

        self.main_layout.addLayout(self.left_layout, 1)

        # RIGHT PANEL (Dual View)
        self.plotter = QtInteractor(self.central_widget, shape=(1, 2))
        self.main_layout.addWidget(self.plotter.interactor, 4)
        self.plotter.link_views()

    # -------------------------
    # Load STEP
    # -------------------------
    def load_step(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select STEP File", "", "STEP Files (*.step *.stp)"
        )

        if file_path:
            self.step_file_path = file_path
            QMessageBox.information(self, "Success", "STEP file loaded.")

    # -------------------------
    # Load ANSYS CSV
    # -------------------------
    def load_ansys(self):
        file_path, _ = QFileDialog.getOpenFileName(
            self, "Select ANSYS CSV", "", "CSV Files (*.csv)"
        )

        if file_path:
            self.ansys_csv_path = file_path
            QMessageBox.information(self, "Success", "ANSYS CSV loaded.")

    # -------------------------
    # Main Visualization
    # -------------------------
    def visualize(self):

        if not self.step_file_path:
            QMessageBox.warning(self, "Error", "Please load STEP file.")
            return

        if not self.ansys_csv_path:
            QMessageBox.warning(self, "Error", "Please load ANSYS CSV.")
            return

        # -------- Load Geometry --------
        try:
            cad_mesh = pv.read(self.step_file_path)
        except:
            QMessageBox.warning(self, "Error", "Failed to read STEP file.")
            return

        # Convert to surface if needed
        if isinstance(cad_mesh, pv.MultiBlock):
            cad_mesh = cad_mesh.combine()

        # Generate volumetric mesh
        volume_mesh = cad_mesh.delaunay_3d()
        surface = volume_mesh.extract_surface()

        # -------- Load ANSYS Data --------
        df_ansys = pd.read_csv(self.ansys_csv_path)

        ansys_temp = df_ansys["Temperature"].values

        # Match node count safely
        if len(ansys_temp) != surface.n_points:
            QMessageBox.warning(
                self,
                "Mismatch",
                "ANSYS node count does not match CAD mesh."
            )
            return

        surface["ANSYS_Temp"] = ansys_temp

        # -------- AI Prediction (Surrogate Model) --------
        points = surface.points

        # Example AI surrogate: simple spatial function
        # Here we have to change the below code such that the input is the array predicted by the AI model
        ai_temp = (
            200
            + 50 * np.sin(points[:, 0] * 0.01)
            + 30 * np.cos(points[:, 1] * 0.01)
            - 20 * points[:, 2]
        )

        surface["AI_Temp"] = ai_temp

        # -------- Error + RMSE --------
        error = ai_temp - ansys_temp
        rmse = np.sqrt(np.mean(error ** 2))

        vmin = min(ai_temp.min(), ansys_temp.min())
        vmax = max(ai_temp.max(), ansys_temp.max())

        # -------- Clear Panels --------
        self.plotter.subplot(0, 0)
        self.plotter.clear()

        self.plotter.subplot(0, 1)
        self.plotter.clear()

        # -------- LEFT → AI --------
        self.plotter.subplot(0, 0)
        self.plotter.add_mesh(
            surface,
            scalars="AI_Temp",
            cmap="jet",
            smooth_shading=True,
            clim=[vmin, vmax]
        )
        self.plotter.add_text("AI Prediction", font_size=10)
        self.plotter.add_text(f"RMSE: {rmse:.3f} °C",
                              position="lower_left",
                              font_size=10)

        # -------- RIGHT → ANSYS --------
        self.plotter.subplot(0, 1)
        self.plotter.add_mesh(
            surface,
            scalars="ANSYS_Temp",
            cmap="jet",
            smooth_shading=True,
            clim=[vmin, vmax]
        )
        self.plotter.add_text("ANSYS Simulation", font_size=10)

        self.plotter.subplot(0, 0)
        self.plotter.reset_camera()
        self.plotter.render()


if __name__ == "__main__":
    app = QApplication(sys.argv)
    window = MainWindow()
    window.show()
    sys.exit(app.exec_())