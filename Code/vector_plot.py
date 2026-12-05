import numpy as np
import matplotlib.pyplot as plt


# ==========================================================
# SPHERICAL-BASIS COMPONENTS -> CARTESIAN COMPONENTS
# ==========================================================

def spherical_to_cartesian(Vr, Vtheta, Vphi, theta_deg, phi_deg):

    theta = np.radians(theta_deg)
    phi = np.radians(phi_deg)

    Vx = (
        Vr * np.sin(theta) * np.cos(phi)
        + Vtheta * np.cos(theta) * np.cos(phi)
        - Vphi * np.sin(phi)
    )

    Vy = (
        Vr * np.sin(theta) * np.sin(phi)
        + Vtheta * np.cos(theta) * np.sin(phi)
        + Vphi * np.cos(phi)
    )

    Vz = (
        Vr * np.cos(theta)
        - Vtheta * np.sin(theta)
    )

    return np.array([Vx, Vy, Vz])


# ==========================================================
# TEST VALUES
# ==========================================================

A_sph = np.array([1.0, 2.0, 3.0])
B_sph = np.array([4.0, 5.0, 6.0])

C_sph = np.cross(A_sph, B_sph)

theta_deg = 45
phi_deg = 45


# ==========================================================
# CONVERT FOR 3D PLOTTING
# ==========================================================

A = spherical_to_cartesian(*A_sph, theta_deg, phi_deg)
B = spherical_to_cartesian(*B_sph, theta_deg, phi_deg)
C = spherical_to_cartesian(*C_sph, theta_deg, phi_deg)


# ==========================================================
# FIGURE
# Left = graph
# Right = information
# ==========================================================

fig = plt.figure(figsize=(13, 8))

ax = fig.add_axes(
    [0.05, 0.10, 0.65, 0.80],
    projection="3d"
)


# ==========================================================
# FIND COMMON SCALE
# ==========================================================

all_vectors = np.vstack([A, B, C])

limit = np.max(np.abs(all_vectors))

if limit < 1:
    limit = 1

limit = limit * 1.30


# ==========================================================
# DRAW VECTORS
# ==========================================================

def draw_vector(vector, color, name, width):

    if np.linalg.norm(vector) < 1e-10:
        return

    ax.quiver(
        0, 0, 0,
        vector[0],
        vector[1],
        vector[2],
        color=color,
        linewidth=width,
        arrow_length_ratio=0.12,
        label=name
    )

    # Endpoint
    ax.scatter(
        vector[0],
        vector[1],
        vector[2],
        color=color,
        s=35
    )

    # Clean coordinate label
    label = (
        f"{name}\n"
        f"({vector[0]:.2f}, "
        f"{vector[1]:.2f}, "
        f"{vector[2]:.2f})"
    )

    ax.text(
        vector[0],
        vector[1],
        vector[2],
        "   " + label,
        color=color,
        fontsize=9,
        fontweight="bold"
    )


draw_vector(A, "blue", "A", 2.5)
draw_vector(B, "green", "B", 2.5)
draw_vector(C, "red", "A×B", 3.5)


# ==========================================================
# ORIGIN
# ==========================================================

ax.scatter(
    0, 0, 0,
    color="black",
    s=55
)

ax.text(
    0, 0, 0,
    "  O",
    color="black",
    fontsize=10,
    fontweight="bold"
)


# ==========================================================
# CLEAR REFERENCE AXES
# ==========================================================

axis_length = limit * 0.85

# +X
ax.quiver(
    0, 0, 0,
    axis_length, 0, 0,
    color="gray",
    alpha=0.45,
    arrow_length_ratio=0.06
)

# +Y
ax.quiver(
    0, 0, 0,
    0, axis_length, 0,
    color="gray",
    alpha=0.45,
    arrow_length_ratio=0.06
)

# +Z
ax.quiver(
    0, 0, 0,
    0, 0, axis_length,
    color="gray",
    alpha=0.45,
    arrow_length_ratio=0.06
)

ax.text(axis_length, 0, 0, " +X", fontsize=10)
ax.text(0, axis_length, 0, " +Y", fontsize=10)
ax.text(0, 0, axis_length, " +Z", fontsize=10)


# ==========================================================
# CLEAR THETA AND PHI ROTATION INDICATORS
# ==========================================================

theta = np.radians(theta_deg)
phi = np.radians(phi_deg)

rotation_radius = limit * 0.22


# ----------------------------------------------------------
# PHI ROTATION
# +X direction -> radial projection in XY plane
# ----------------------------------------------------------

phi_arc = np.linspace(0, phi, 80)

px = rotation_radius * np.cos(phi_arc)
py = rotation_radius * np.sin(phi_arc)
pz = np.zeros_like(phi_arc)

# Complete orange curved arc
ax.plot(
    px,
    py,
    pz,
    color="orange",
    linewidth=3
)

# Reference line showing where phi starts (+X)
ax.plot(
    [0, px[0]],
    [0, py[0]],
    [0, 0],
    color="orange",
    linestyle=":",
    linewidth=1.5,
    alpha=0.7
)

# Reference line showing where phi ends
ax.plot(
    [0, px[-1]],
    [0, py[-1]],
    [0, 0],
    color="orange",
    linestyle=":",
    linewidth=1.5,
    alpha=0.7
)

# Large clear arrowhead at END of phi arc
i = -7

ax.quiver(
    px[i],
    py[i],
    pz[i],

    px[-1] - px[i],
    py[-1] - py[i],
    0,

    color="orange",
    linewidth=3,
    arrow_length_ratio=0.8
)


# ----------------------------------------------------------
# THETA ROTATION
# +Z direction -> radial direction
# ----------------------------------------------------------

theta_arc = np.linspace(0, theta, 80)

tx = (
    rotation_radius
    * np.sin(theta_arc)
    * np.cos(phi)
)

ty = (
    rotation_radius
    * np.sin(theta_arc)
    * np.sin(phi)
)

tz = (
    rotation_radius
    * np.cos(theta_arc)
)

# Complete magenta curved arc
ax.plot(
    tx,
    ty,
    tz,
    color="magenta",
    linewidth=3
)

# Starting reference: +Z
ax.plot(
    [0, tx[0]],
    [0, ty[0]],
    [0, tz[0]],
    color="magenta",
    linestyle=":",
    linewidth=1.5,
    alpha=0.7
)

# Ending reference
ax.plot(
    [0, tx[-1]],
    [0, ty[-1]],
    [0, tz[-1]],
    color="magenta",
    linestyle=":",
    linewidth=1.5,
    alpha=0.7
)

# Large clear arrowhead at END of theta arc
i = -7

ax.quiver(
    tx[i],
    ty[i],
    tz[i],

    tx[-1] - tx[i],
    ty[-1] - ty[i],
    tz[-1] - tz[i],

    color="magenta",
    linewidth=3,
    arrow_length_ratio=0.8
)

# ==========================================================
# AXIS SETTINGS
# ==========================================================

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_zlim(-limit, limit)

ax.set_box_aspect((1, 1, 1))

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.grid(True)


# ==========================================================
# CAMERA VIEW
# ==========================================================

ax.view_init(
    elev=22,
    azim=-55
)


# ==========================================================
# TITLE
# ==========================================================

ax.set_title(
    "3D Vector Cross Product Visualization",
    fontsize=15,
    fontweight="bold",
    pad=15
)


# ==========================================================
# LEGEND
# ==========================================================

ax.legend(
    loc="upper left"
)


# ==========================================================
# RIGHT-SIDE INFORMATION PANEL
# ==========================================================

info = (
    "SPHERICAL ORIENTATION\n"
    "────────────────────\n\n"

    f"θ = {theta_deg}°\n"
    "Polar angle\n"
    "Rotation: +Z → radial direction\n\n"

    f"φ = {phi_deg}°\n"
    "Azimuth angle\n"
    "Rotation: +X → +Y in XY plane\n\n"

    "SPHERICAL COMPONENTS\n"
    "────────────────────\n\n"

    f"A = {A_sph[0]:.1f} aᵣ "
    f"+ {A_sph[1]:.1f} aθ "
    f"+ {A_sph[2]:.1f} aφ\n\n"

    f"B = {B_sph[0]:.1f} aᵣ "
    f"+ {B_sph[1]:.1f} aθ "
    f"+ {B_sph[2]:.1f} aφ\n\n"

    f"A × B = {C_sph[0]:.1f} aᵣ "
    f"+ {C_sph[1]:.1f} aθ "
    f"+ {C_sph[2]:.1f} aφ\n\n"

    f"|A × B| = {np.linalg.norm(C_sph):.3f}"
)


fig.text(
    0.73,
    0.82,
    info,
    fontsize=10,
    verticalalignment="top",
    family="monospace",
    bbox=dict(
        boxstyle="round,pad=0.8",
        facecolor="white",
        edgecolor="gray",
        alpha=0.95
    )
)


plt.show()