import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Circle, Wedge, Polygon

# 1. Core dimensions (matching lobe_3)
r_in = 3.0
r_out = 7.1716
R0 = r_in + (r_out - r_in) / 2.0
hub_dist = 2.0 * R0
r_blade_out = r_out + 1.5  # Approximate outer blade radius for visualization

fig, ax = plt.subplots(figsize=(9, 9))
ax.set_aspect('equal')

# Helper to get (x, y) on the hub ring
def hub_xy(angle_deg):
    rad = np.radians(angle_deg)
    return hub_dist * np.cos(rad), hub_dist * np.sin(rad)

pos_angles = [30.0, 150.0, 270.0]
neg_angles = [90.0, 210.0, 330.0]
pos_hubs = [hub_xy(a) for a in pos_angles]
neg_hubs = [hub_xy(a) for a in neg_angles]

# 2. Draw the 3 origin_planes (30°, 90°, 150°) dividing space into 6 pie slices
ray_len = hub_dist + r_blade_out + 3.0
for ang in (30.0, 90.0, 150.0):
    rad = np.radians(ang)
    dx, dy = ray_len * np.cos(rad), ray_len * np.sin(rad)
    ax.plot([-dx, dx], [-dy, dy], color='gray', linestyle='--', linewidth=1, alpha=0.6)

# 3. Draw the 6 inner equilateral triangles (Part B) & hexagon chord planes
all_hub_angles = [30.0, 90.0, 150.0, 210.0, 270.0, 330.0]
for i in range(6):
    p1 = hub_xy(all_hub_angles[i])
    p2 = hub_xy(all_hub_angles[(i + 1) % 6])
    # Shade each equilateral triangle inside the hexagon
    tri = Polygon([(0, 0), p1, p2], closed=True, facecolor='#e8f4f8', edgecolor='black', linewidth=1.8, alpha=0.5)
    ax.add_patch(tri)
    # Label triangle center
    cx_t, cy_t = (p1[0] + p2[0]) / 3.0, (p1[1] + p2[1]) / 3.0
    ax.text(cx_t, cy_t, f"Tri {i+1}", fontsize=8, color='#335566', ha='center', va='center')

# 4. Part A: Outward-curving Main Lobes on pos_hubs (4 x 60° wedges = 240°)
for idx, (ang, (cx, cy)) in enumerate(zip(pos_angles, pos_hubs)):
    # Inner circular flux trap (r < r_in)
    ax.add_patch(Circle((cx, cy), r_in, facecolor='#b3d9ff', edgecolor='#1a73e8', linewidth=1.2, alpha=0.6))
    # 4 outward fuel wedges
    for w in range(4):
        start_deg = ang - 120.0 + w * 60.0
        wedge = Wedge((cx, cy), r_out, start_deg, start_deg + 60.0, width=(r_out - r_in),
                      facecolor='#fbbc04', edgecolor='#b06000', linewidth=1.2, alpha=0.8)
        ax.add_patch(wedge)
        # Outer blade arc outline
        blade_arc = Wedge((cx, cy), r_blade_out, start_deg, start_deg + 60.0, width=0.8,
                          facecolor='none', edgecolor='#1a73e8', linestyle=':', linewidth=1.2)
        ax.add_patch(blade_arc)
    
    ax.plot(cx, cy, 'bo', markersize=4.5)
    ax.text(cx, cy, f" P{idx}\n\n({int(ang)}°)", fontsize=9, fontweight='bold', color='navy', ha='center', va='center')
_outer_blade_arc = blade_arc  # Keep reference for legend
# 5. Part B: Inward-curving Pinch Wedges on neg_hubs (2 x 60° wedges per neg_hub)
pinch_specs = [
    (2,  90.0),  # Tri 0 (-30 to 30)
    (0, -90.0),  # Tri 1 (30 to 90)
    (0, -150.0), # Tri 2 (90 to 150)
    (1,  30.0),  # Tri 3 (150 to 210)
    (1, -30.0),  # Tri 4 (210 to 270)
    (2,  150.0), # Tri 5 (270 to 330)
]
for neg_idx, rot_deg in pinch_specs:
    cx, cy = neg_hubs[neg_idx]
    # Inward-curving fuel wedge
    wedge = Wedge((cx, cy), r_out, rot_deg, rot_deg + 60.0, width=(r_out - r_in),
                  facecolor='#ea4335', edgecolor='#8c1d18', linewidth=1.2, alpha=0.75)
    ax.add_patch(wedge)
    # Central conformal blade arc outline (pinching the central flux trap)
    blade_arc = Wedge((cx, cy), r_blade_out, rot_deg, rot_deg + 60.0, width=0.8,
                      facecolor='none', edgecolor='#8c1d18', linestyle=':', linewidth=1.2)
    ax.add_patch(blade_arc)
_inner_blade_arc = blade_arc  # Keep reference for legend
ax.legend([_outer_blade_arc, _inner_blade_arc], ['Outer Blade Arc', 'Inner Blade Arc'], loc='lower right', fontsize=14)

for idx, (ang, (cx, cy)) in enumerate(zip(neg_angles, neg_hubs)):
    ax.plot(cx, cy, 'ro', markersize=4.5)
    ax.text(cx, cy, f" N{idx}\n\n({int(ang)}°)", fontsize=9, fontweight='bold', color='darkred', ha='center', va='center')

# Mark origin (center of the central triangular flux trap)
ax.plot(0, 0, 'k+', markersize=10, markeredgewidth=2)
ax.text(0, -1.2, "Central\nFlux Trap", fontsize=8, fontweight='bold', ha='center', va='top')

# Formatting
limit = hub_dist + r_blade_out + 2.0
ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
#ax.set_title("3-Lobe Serpentine Core Geometry Skeleton (lobe_3)", fontsize=13, fontweight='bold')
ax.set_xlabel("X (cm)")
ax.set_ylabel("Y (cm)")
ax.grid(True, linestyle=':', alpha=0.3)

plt.tight_layout()
plt.savefig("revolver_core_geometry_skeleton.png", dpi=600)
#plt.show()