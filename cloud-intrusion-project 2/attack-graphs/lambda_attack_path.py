import networkx as nx
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D

# ============================================================
# CloudIntrusion — Lambda Privilege Escalation Attack Path
# ============================================================

# ------------------------------------------------------------
# 1. NODES  (label uses \n so text always fits inside the circle)
# ------------------------------------------------------------
nodes = {
    "chris":              ("Chris\nIAM User",          "identity"),
    "assume_role":        ("sts:\nAssumeRole",         "permission"),
    "lambda_manager":     ("Lambda\nManager Role",     "role"),
    "lambda_permissions": ("lambda:*",                 "permission"),
    "passrole":           ("iam:\nPassRole",           "permission"),
    "admin_function":     ("admin_\nfunction\nLambda", "resource"),
    "debug_role":         ("Debug\nRole",              "role"),
    "admin_access":       ("Administrator\nAccess",    "privilege"),
}

# ------------------------------------------------------------
# 2. EDGES  (source, target, label, is_escalation)
# ------------------------------------------------------------
edges = [
    ("chris",              "assume_role",        "allowed",     False),
    ("assume_role",        "lambda_manager",     "assumes",     False),
    ("lambda_manager",     "lambda_permissions", "has",         False),
    ("lambda_manager",     "passrole",           "has",         False),
    ("lambda_permissions", "admin_function",     "creates",     False),
    ("passrole",           "admin_function",     "passes",      False),
    ("admin_function",     "debug_role",         "uses",        False),
    ("debug_role",         "admin_access",       "provides",    True),
    ("admin_function",     "admin_access",       "executes as", True),
]

G = nx.DiGraph()
for node_id, (label, ntype) in nodes.items():
    G.add_node(node_id, label=label, type=ntype)
for s, t, rel, esc in edges:
    G.add_edge(s, t, relationship=rel, escalation=esc)

# ------------------------------------------------------------
# 3. LAYERED LEFT-TO-RIGHT LAYOUT (wider gaps on the first edges)
# ------------------------------------------------------------
pos = {
    "chris":              (0.0,  0.0),
    "assume_role":        (2.0,  0.0),
    "lambda_manager":     (4.0,  0.0),
    "lambda_permissions": (5.7,  1.3),
    "passrole":           (5.7, -1.3),
    "admin_function":     (7.4,  0.0),
    "debug_role":         (8.8, -1.5),
    "admin_access":       (10.2, 0.0),
}

# ------------------------------------------------------------
# 4. STYLE
# ------------------------------------------------------------
BG          = "#0F172A"
NODE_SIZE   = 10500
EDGE_NORMAL = "#94A3B8"
EDGE_DANGER = "#F87171"

colors = {
    "identity":   "#60A5FA",
    "permission": "#2DD4BF",
    "role":       "#818CF8",
    "resource":   "#38BDF8",
    "privilege":  "#C084FC",
}
node_colors = [colors[G.nodes[n]["type"]] for n in G.nodes]

fig, ax = plt.subplots(figsize=(20, 9))
fig.patch.set_facecolor(BG)
ax.set_facecolor(BG)

# ------------------------------------------------------------
# 5. DRAW EDGES (normal first, escalation on top)
# ------------------------------------------------------------
normal = [(s, t) for s, t, d in G.edges(data=True) if not d["escalation"]]
danger = [(s, t) for s, t, d in G.edges(data=True) if d["escalation"]]

for edgelist, color, width in [(normal, EDGE_NORMAL, 2.5), (danger, EDGE_DANGER, 3.5)]:
    nx.draw_networkx_edges(
        G, pos, ax=ax, edgelist=edgelist,
        arrows=True, arrowstyle="-|>", arrowsize=28,
        edge_color=color, width=width,
        node_size=NODE_SIZE,
    )

# ------------------------------------------------------------
# 6. DRAW NODES + LABELS
# ------------------------------------------------------------
nx.draw_networkx_nodes(
    G, pos, ax=ax,
    node_color=node_colors, node_size=NODE_SIZE,
    edgecolors="#F8FAFC", linewidths=3,
)

nx.draw_networkx_labels(
    G, pos, ax=ax,
    labels={n: d["label"] for n, d in G.nodes(data=True)},
    font_size=11, font_weight="bold", font_color="#0F172A",
)

# ------------------------------------------------------------
# 7. EDGE LABELS
# ------------------------------------------------------------
for danger_flag, color in [(False, "#E2E8F0"), (True, "#FECACA")]:
    nx.draw_networkx_edge_labels(
        G, pos, ax=ax,
        edge_labels={(s, t): d["relationship"]
                     for s, t, d in G.edges(data=True)
                     if d["escalation"] == danger_flag},
        font_size=10, font_weight="bold", font_color=color,
        label_pos=0.5, rotate=False,
        bbox=dict(boxstyle="round,pad=0.3", facecolor="#1E293B",
                  edgecolor=EDGE_DANGER if danger_flag else "#475569", alpha=1.0),
    )

# ------------------------------------------------------------
# 8. TITLE
# ------------------------------------------------------------
fig.suptitle("CloudIntrusion — Lambda Privilege Escalation Attack Path",
             fontsize=24, fontweight="bold", color="white", y=0.97)
ax.set_title("Identity → Role Assumption → Lambda Abuse → Administrative Privilege",
             fontsize=13, color="#CBD5E1", pad=8)

# ------------------------------------------------------------
# 9. LEGEND
# ------------------------------------------------------------
handles = [
    Line2D([], [], marker="o", linestyle="", markersize=16, markerfacecolor=c,
           markeredgecolor="#F8FAFC", markeredgewidth=2, label=name)
    for name, c in [("Identity", colors["identity"]), ("Permission", colors["permission"]),
                    ("IAM Role", colors["role"]), ("AWS Resource", colors["resource"]),
                    ("Privilege", colors["privilege"])]
]
handles.append(Line2D([], [], color=EDGE_DANGER, linewidth=3, label="Escalation edge"))

legend = ax.legend(
    handles=handles, title="LEGEND", loc="upper left", bbox_to_anchor=(0.0, 0.0, 1, 1),
    frameon=True, facecolor="#1E293B", edgecolor="#64748B", framealpha=1.0,
    fontsize=12, title_fontsize=13, borderpad=1.2, labelspacing=1.0,
)
legend.get_title().set_color("white")
for t in legend.get_texts():
    t.set_color("#F8FAFC")

# ------------------------------------------------------------
# 10. FINISH
# ------------------------------------------------------------
ax.set_axis_off()
ax.set_xlim(-0.9, 11.1)
ax.set_ylim(-2.3, 2.3)
fig.tight_layout(rect=(0, 0, 1, 0.94))

plt.savefig("lambda_attack_path.png", dpi=300, bbox_inches="tight", facecolor=BG)
plt.show()
