from PyQt5.QtWidgets import QFileDialog

def file_selector(parent=None):
    """Open a Qt file dialog and return the chosen file path (single file).

    Returns an empty string if the user cancels.
    """
    path, _ = QFileDialog.getOpenFileName(parent, "Select file", "", "CSV Files (*.csv);;All Files (*)")
    return path
