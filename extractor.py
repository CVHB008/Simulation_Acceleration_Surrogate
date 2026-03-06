# extractor.py

import gmsh
import numpy as np
import pandas as pd
import os

def extract_step_to_csv(step_path, csv_path, msh_path):
    
    gmsh.initialize()
    gmsh.model.add("model")

    gmsh.model.occ.importShapes(step_path)
    gmsh.model.occ.synchronize()

    gmsh.model.mesh.generate(3)

    nodeTags, nodeCoords, _ = gmsh.model.mesh.getNodes()
    nodes = np.array(nodeCoords).reshape(-1, 3)

    # Save mesh
    gmsh.write(msh_path)
    gmsh.finalize()

    # Save nodes reference CSV
    df = pd.DataFrame({
        "NodeTag": nodeTags,
        "x": nodes[:, 0],
        "y": nodes[:, 1],
        "z": nodes[:, 2]
    })

    df.to_csv(csv_path, index=False)

    print("Extraction completed.")
    print("Nodes:", nodes.shape)

    return nodes, nodeTags