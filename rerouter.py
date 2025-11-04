import streamlit as st
import networkx as nx
import matplotlib.pyplot as plt
import time

# ------------------------------------------------------
# Page Setup
# ------------------------------------------------------
st.set_page_config(page_title="Smart Route Planner", layout="wide")
st.sidebar.title("Navigation")
page = st.sidebar.radio(
    "Select a Section",
    ["1. City Graph Setup", "2. Smart Route Planner"]
)

# ------------------------------------------------------
# Shared Graph Data
# ------------------------------------------------------
G = nx.Graph()
edges = [
    ("Warehouse", "A", 4),
    ("Warehouse", "B", 2),
    ("A", "C", 3),
    ("B", "C", 1),
    ("B", "D", 7),
    ("C", "E", 8),
    ("D", "E", 2),
    ("E", "F", 3),
    ("F", "G", 1),
    ("C", "G", 6)
]
G.add_weighted_edges_from(edges)
locations = list(G.nodes)

# ------------------------------------------------------
# PAGE 1 – City Graph Setup 
# ------------------------------------------------------
if page == "1. City Graph Setup":
    st.title("City Graph Setup and Visualization")

    st.write("""
    This section represents the delivery network as a weighted graph.
    Each node corresponds to a delivery location, while each edge denotes 
    a route with a specific distance (in km). The graph serves as the base 
    for route planning in the next section.
    """)

    pos = nx.spring_layout(G, seed=42)
    plt.figure(figsize=(8, 6))
    nx.draw(G, pos, with_labels=True, node_color="lightblue", node_size=1500, font_size=10)
    nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, "weight"))
    st.pyplot(plt)

    st.info("Graph successfully created! Use the next section to plan your delivery routes.")

# ------------------------------------------------------
# PAGE 2 – Smart Route Planner 
# ------------------------------------------------------
elif page == "2. Smart Route Planner":
    st.title("Smart Route Planner using Dijkstra’s Algorithm")

    st.write("""
    This module finds the **shortest path** between two delivery points 
    using Dijkstra’s Algorithm. It ensures efficient delivery route selection 
    to minimize distance and time.
    """)

    col1, col2 = st.columns(2)
    with col1:
        source = st.selectbox("Select Source Location", locations, index=0)
    with col2:
        destination = st.selectbox("Select Destination Location", locations, index=len(locations) - 1)

    def find_shortest_path(graph, start, goal):
        try:
            path = nx.dijkstra_path(graph, start, goal, weight="weight")
            distance = nx.dijkstra_path_length(graph, start, goal, weight="weight")
            return path, distance
        except nx.NetworkXNoPath:
            return None, None

    if st.button("Find Optimal Route"):
        start_time = time.time()
        path, distance = find_shortest_path(G, source, destination)
        end_time = time.time()

        if path:
            st.success(f"Optimal Route Found: {' → '.join(path)}")
            st.info(f"Total Distance: {distance} km")
            st.caption(f"Computation Time: {round((end_time - start_time)*1000, 3)} ms")

            pos = nx.spring_layout(G, seed=42)
            plt.figure(figsize=(8, 6))
            nx.draw(G, pos, with_labels=True, node_color="lightgrey", node_size=1500)
            nx.draw_networkx_edge_labels(G, pos, edge_labels=nx.get_edge_attributes(G, "weight"))
            path_edges = list(zip(path, path[1:]))
            nx.draw_networkx_edges(G, pos, edgelist=path_edges, edge_color="red", width=3)
            nx.draw_networkx_nodes(G, pos, nodelist=path, node_color="lightgreen", node_size=1600)
            st.pyplot(plt)
        else:
            st.error("No valid route found between the selected points.")

    with st.expander("How it Works"):
        st.write("""
        Dijkstra’s Algorithm finds the shortest path in a weighted graph by 
        iteratively expanding the least costly route. It is widely used in 
        navigation and delivery systems to identify optimal routes and 
        minimize transportation costs.
        """)
