# Planarity Testing - Viva Study Guide

This project checks if a graph is **Planar** (can be drawn without edges crossing). 

## 📝 Key Concepts for Viva

### 1. Definition
A graph is **Planar** if it can be embedded in the plane (drawn on paper) such that no two edges intersect except at their endpoints.

### 2. Euler's Formula
For any **connected planar graph**:
> **V - E + F = 2**
*   **V**: Number of Vertices (Nodes)
*   **E**: Number of Edges
*   **F**: Number of Faces (Regions, including the infinite outer region)

### 3. The "3V - 6" Rule
This is a quick way to prove a graph is **NOT** planar.
*   If a simple graph is planar and has **V ≥ 3**, then: **E ≤ 3V - 6**
*   If the graph has **no triangles** (like K3,3), then: **E ≤ 2V - 4**

### 4. Kuratowski's Theorem (Most Important)
A graph is planar **if and only if** it does not contain a subgraph that is a "subdivision" of:
*   **K5**: The complete graph with 5 vertices.
*   **K3,3**: The complete bipartite graph with two sets of 3 vertices.

---

## 🚀 How to Run
1. Navigate to the folder:
   ```bash
   cd "maths-Q2-Planarity Testing"
   ```
2. Run the script:
   ```bash
   python main.py
   ```

## 📊 Example Results
*   **K5**: Not Planar (Fails Kuratowski's)
*   **K3,3**: Not Planar (Fails Kuratowski's)
*   **Cube Graph**: Planar
*   **Star Graph**: Planar
