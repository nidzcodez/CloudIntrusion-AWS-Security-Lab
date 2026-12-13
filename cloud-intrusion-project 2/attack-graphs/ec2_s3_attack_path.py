import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# ============================================================
# EC2 to S3 Data Access Path  (static evidence graph)
# ============================================================

# -------------------------
# Nodes: id -> (title, detail, type)
# -------------------------
nodes = {
    "ec2":      ("EC2\nInstance",
                 "ID:\ni-0b2bc48b7bb29e8b2",
                 "compute"),
    "imds":     ("IMDS",
                 "Instance Metadata Service\nEndpoint: 169.254.169.254",
                 "metadata"),
    "role":     ("Attached\nIAM Role",
                 "Name:\ncg-banking-WAF-Role-\ncgidnem2v71zva",
                 "role"),
    "bucket":   ("S3\nBucket",
                 "Name:\ncg-cardholder-data-bucket-\ncgidnem2v71zva",
                 "resource"),
    "objects":  ("Data\nObjects",
                 "cardholder_data_primary.csv\n"
                 "cardholder_data_secondary.csv\n"
                 "cardholders_corporate.csv\n"
                 "goat.png",
                 "data"),
    "evidence": ("Local\nEvidence\nDirectory",
                 "./cardholder-data",
                 "evidence"),
}

# -------------------------
# Relationships
# -------------------------
edges = [
    ("ec2",     "imds",     "metadata\naccess"),
    ("imds",    "role",     "identifies\nattached role"),
    ("role",    "bucket",   "authorized\nS3 access"),
    ("bucket",  "objects",  "contains"),
    ("objects", "evidence", "copied for\nlab evidence"),
]

G = nx.DiGraph()
for node_id, (title, detail, ntype) in nodes.items():
    G.add_node(node_id, title=title, detail=detail, node_type=ntype)
for s, t, label in edges:
    G.add_edge(s, t, label=label)

# -------------------------
# Style
# -------------------------
BG        = "#0F172A"
NODE_SIZE = 9500

node_colors = {
    "compute":  "#60A5FA",
    "metadata": "#2DD4BF",
    "role":     "#818CF8",
    "resource": "#38BDF8",
    "data":     "#C084FC",
    "evidence": "#FBBF24",
}
colors = [node_colors[G.nodes[n]["node_type"]] for n in G.nodes]

# -------------------------
# Zig-zag layout (network look)
# -------------------------
pos = {
    "ec2":      (0.0,  -1.2),
    "imds":     (4.0,   1.2),
    "role":     (8.0,  -1.2),
    "bucket":   (12.0,  1.2),
    "objects":  (16.0, -1.2),
    "evidence": (20.0,  1.2),
}
top_row = {n for n, (x, y) in pos.items() if y > 0}

# -------------------------
# Figure
# -------------------------
fig, ax = plt.subplots(figsize=(24, 9))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

# Edges
nx.draw_networkx_edges(
    G, pos, ax=ax,
    edge_color="#94A3B8", width=2.5,
    arrows=True, arrowsize=28, arrowstyle="-|>",
    node_size=NODE_SIZE,
)

# Nodes
nx.draw_networkx_nodes(
    G, pos, ax=ax,
    node_color=colors, node_size=NODE_SIZE,
    edgecolors="#F8FAFC", linewidths=3,
)

# Titles inside circles
nx.draw_networkx_labels(
    G, pos, ax=ax,
    labels={n: d["title"] for n, d in G.nodes(data=True)},
    font_size=11, font_weight="bold", font_color="#0F172A",
)

# Details outside circles (above top row, below bottom row)
for n, (x, y) in pos.items():
    if n in top_row:
        ax.text(x, y + 0.85, G.nodes[n]["detail"], ha="center", va="bottom",
                fontsize=10, color="#CBD5E1", linespacing=1.5)
    else:
        ax.text(x, y - 0.85, G.nodes[n]["detail"], ha="center", va="top",
                fontsize=10, color="#CBD5E1", linespacing=1.5)

# Edge labels
nx.draw_networkx_edge_labels(
    G, pos, ax=ax,
    edge_labels=nx.get_edge_attributes(G, "label"),
    font_size=10, font_weight="bold", font_color="#E2E8F0",
    label_pos=0.5, rotate=False,
    bbox=dict(boxstyle="round,pad=0.3", facecolor="#1E293B",
              edgecolor="#475569", alpha=1.0),
)

# -------------------------
# Title
# -------------------------
fig.suptitle("EC2 to S3 Data Access Path",
             fontsize=24, fontweight="bold", color="white", y=0.97)
ax.set_title("Instance Metadata → Attached Role → S3 Bucket → Local Evidence",
             fontsize=13, color="#CBD5E1", pad=8)

# -------------------------
# Legend
# -------------------------
legend_items = [
    Line2D([0], [0], marker="o", linestyle="", markersize=16,
           markerfacecolor=node_colors[k], markeredgecolor="#F8FAFC",
           markeredgewidth=2, label=label)
    for k, label in [
        ("compute",  "Compute / Instance"),
        ("metadata", "Metadata Service"),
        ("role",     "IAM Role"),
        ("resource", "AWS Resource"),
        ("data",     "Sensitive Data"),
        ("evidence", "Local Evidence"),
    ]
]

legend = ax.legend(
    handles=legend_items, title="LEGEND", loc="upper left",
    frameon=True, facecolor="#1E293B", edgecolor="#64748B", framealpha=1.0,
    fontsize=12, title_fontsize=13, borderpad=1.2, labelspacing=1.0,
)
legend.get_title().set_color("white")
for t in legend.get_texts():
    t.set_color("#F8FAFC")

# -------------------------
# Finish
# -------------------------
ax.set_axis_off()
ax.set_xlim(-2.2, 22.6)
ax.set_ylim(-4.0, 3.6)
fig.tight_layout(rect=(0, 0, 1, 0.94))

plt.savefig("ec2_to_s3_data_access_path.png",
            dpi=300, bbox_inches="tight", facecolor=BG)
plt.show()
