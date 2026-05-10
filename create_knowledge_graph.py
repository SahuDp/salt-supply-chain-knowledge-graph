import networkx as nx
import matplotlib.pyplot as plt
import os

print("\n===================================")
print(" GENERATING KNOWLEDGE GRAPH ")
print("===================================\n")

# Create directed graph
G = nx.DiGraph()

# CORE SUPPLY CHAIN FLOW

# Origin
G.add_edge(
    'Khewra Salt Mine',
    'Salt Processing Unit'
)

# Processing
G.add_edge(
    'Salt Processing Unit',
    'Karachi Port'
)

# Shipping
G.add_edge(
    'Karachi Port',
    'Global Shipping Network'
)

# Warehouse
G.add_edge(
    'Global Shipping Network',
    'Dubai Warehouse'
)

# B2B Distribution
G.add_edge(
    'Dubai Warehouse',
    'Food Industry Buyers'
)

G.add_edge(
    'Dubai Warehouse',
    'Chemical Industry Buyers'
)

G.add_edge(
    'Dubai Warehouse',
    'Retail Distributors'
)

# GLOBAL MARKETS

G.add_edge(
    'Global Shipping Network',
    'Asia Market'
)

G.add_edge(
    'Global Shipping Network',
    'Europe Market'
)

G.add_edge(
    'Global Shipping Network',
    'Middle East Market'
)

# RISK & BREAKDOWN LAYER

G.add_edge(
    'Karachi Port',
    'Port Closure Risk'
)

G.add_edge(
    'Global Shipping Network',
    'Fuel Price Increase'
)

G.add_edge(
    'Global Shipping Network',
    'Weather Disruption'
)

G.add_edge(
    'Dubai Warehouse',
    'Inventory Shortage'
)

G.add_edge(
    'Karachi Port',
    'Labor Strike'
)

print("Knowledge Graph Created Successfully\n")

# GRAPH VISUALIZATION

plt.figure(figsize=(20,14))

# Better layout
pos = nx.spring_layout(
    G,
    k=1.5,
    iterations=100,
    seed=42
)

# Node colors
node_colors = []

for node in G.nodes():

    # Risk nodes
    if (
        'Risk' in node
        or 'Disruption' in node
        or 'Strike' in node
    ):

        node_colors.append('red')

    # B2B buyers
    elif (
        'Buyers' in node
        or 'Distributors' in node
    ):

        node_colors.append('orange')

    # Warehouse
    elif 'Warehouse' in node:

        node_colors.append('purple')

    # Shipping and Port
    elif (
        'Shipping' in node
        or 'Port' in node
    ):

        node_colors.append('skyblue')

    # Markets
    elif 'Market' in node:

        node_colors.append('gold')

    # Core supply chain
    else:

        node_colors.append('lightgreen')

# Draw graph
nx.draw(
    G,
    pos,
    with_labels=True,
    node_color=node_colors,
    edge_color='gray',
    node_size=5000,
    font_size=10,
    font_weight='bold',
    arrows=True
)

# Title
plt.title(
    'Global Salt Supply Chain Knowledge Graph',
    fontsize=24,
    fontweight='bold'
)

# Remove axis
plt.axis('off')

# Create screenshots folder
os.makedirs(
    './screenshots',
    exist_ok=True
)

# Save graph image
plt.savefig(
    './screenshots/knowledge_graph.png',
    dpi=300,
    bbox_inches='tight'
)

print(
    "Knowledge Graph Saved Successfully"
)

print(
    "Location : ./screenshots/knowledge_graph.png"
)

# Show graph
plt.show()

print("\n===================================")
print(" GRAPH VISUALIZATION COMPLETED ")
print("===================================\n")