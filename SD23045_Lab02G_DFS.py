import streamlit as st

# --- Graph Definition ---
graph = {
    'A': ['B', 'D'],
    'B': ['C', 'E', 'G'],
    'C': ['A'],
    'D': ['C'],
    'E': ['H'],
    'G': ['F'],
    'H': ['G','F'],
    'F': []
}

# --- Streamlit Interface ---
st.set_page_config(page_title="DFS Visualizer", page_icon="🌲", layout="centered")
st.title("Depth-First Search (DFS) Visualizer")

st.image("lr1pic.jpg", caption="Directed Graph", use_container_width=True)

start = st.selectbox("Select the starting node:", sorted(graph.keys()), index=0)

def dfs(node, visited, graph):
    if node not in visited:
        visited.append(node)
        for neighbor in sorted(graph[node]):
            dfs(neighbor, visited, graph)
    return visited

if st.button("Run DFS"):
    visited = dfs(start, [], graph)

    st.subheader("Traversal Order:")
    st.write(" → ".join(visited))

    st.subheader("Node Discovery Depth:")
    for depth, node in enumerate(visited):
        st.info(f"Depth {depth} → {node}")

