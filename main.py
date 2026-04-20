import os
try:
    import networkx as nx
    import matplotlib.pyplot as plt
    HAS_LIBS = True
except ImportError:
    HAS_LIBS = False

# ====================== PLANARITY THEORY FOR VIVA ======================
"""
VIVA PREP GUIDE:
1. What is a Planar Graph? 
   - A graph that can be drawn in a plane without any edges crossing.
2. Euler's Formula: 
   - For a connected planar graph: V - E + F = 2 
   - (V=Vertices, E=Edges, F=Faces)
3. The Simple Rule (Necessity Test):
   - For any simple planar graph with V >= 3: E <= 3V - 6
   - If this rule fails, the graph is DEFINITELY NOT planar.
4. Kuratowski's Theorem:
   - A graph is planar IF AND ONLY IF it does not contain a subgraph 
     that is a subdivision of K5 or K3,3.
"""

def check_planarity(edges):
    # 1. Build the graph
    G = nx.Graph()
    G.add_edges_from(edges)
    
    v = G.number_of_nodes()
    e = G.number_of_edges()
    
    print(f"\nAnalyzing Graph: {v} Vertices, {e} Edges")
    
    # 2. Preliminary Math Check (Euler's Corollary)
    # Rule: E <= 3V - 6
    if v >= 3:
        max_edges = 3 * v - 6
        print(f"Checking Rule (E <= 3V - 6): {e} <= {max_edges}")
        if e > max_edges:
            print("❌ Rule Failed: Too many edges to be planar!")
            return False, G
    
    # 3. Comprehensive Check (using Boyer-Myrvold algorithm via NetworkX)
    is_planar, _ = nx.check_planarity(G)
    return is_planar, G

def visualize(G, is_planar, title):
    if not HAS_LIBS:
        print("\n[Install networkx & matplotlib for visuals]")
        return

    plt.figure(figsize=(10, 6))
    
    if is_planar:
        # If planar, try to draw it without crossings
        pos = nx.planar_layout(G)
        color = "#2ecc71" # Green
        status = "PLANAR ✅"
    else:
        # If not planar, use a standard layout
        pos = nx.spring_layout(G)
        color = "#e74c3c" # Red
        status = "NOT PLANAR ❌"

    nx.draw(G, pos, with_labels=True, node_color=color, node_size=1500, 
            font_weight='bold', font_color='white', edge_color='#34495e', width=2)
    
    plt.title(f"{title}\nResult: {status}", fontsize=15, pad=20)
    plt.show()

if __name__ == "__main__":
    print("#"*60)
    print("     ADMC ASSIGNMENT - PLANARITY TESTING TOOL")
    print("#"*60)

    if not HAS_LIBS:
        print("\nError: Please install dependencies first:")
        print("pip install networkx matplotlib")
    else:
        print("\n1. Test K5 (Complete graph with 5 nodes - Non-Planar)")
        print("2. Test K3,3 (Complete Bipartite 3x3 - Non-Planar)")
        print("3. Test Square with Cross (Planar if drawn correctly)")
        print("4. Load from graph.txt")
        
        choice = input("\nEnter choice (1-4): ").strip()
        
        test_edges = []
        name = ""

        if choice == "1":
            # K5: Every node connected to every other node
            from itertools import combinations
            test_edges = list(combinations(range(5), 2))
            name = "K5 Complete Graph"
        elif choice == "2":
            # K3,3: Two sets of 3 nodes, every node in A connected to every node in B
            for i in [1,2,3]:
                for j in [4,5,6]:
                    test_edges.append((i, j))
            name = "K3,3 Utility Graph"
        elif choice == "3":
            test_edges = [(1,2), (2,3), (3,4), (4,1), (1,3)]
            name = "Planar Square with Diagonal"
        elif choice == "4":
            if os.path.exists("graph.txt"):
                with open("graph.txt", 'r') as f:
                    for line in f:
                        if line.strip() and "," in line:
                            u, v = line.strip().split(",")
                            test_edges.append((u.strip(), v.strip()))
                name = "Custom Graph (graph.txt)"
            else:
                print("graph.txt not found!")

        if test_edges:
            is_planar, G = check_planarity(test_edges)
            print(f"\nFinal Result: {'PLANAR ✅' if is_planar else 'NOT PLANAR ❌'}")
            visualize(G, is_planar, name)
