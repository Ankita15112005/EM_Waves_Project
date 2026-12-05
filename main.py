import numpy as np

print("==============================================")
print(" EE315 - Vector Cross Product Calculator")
print("==============================================")

# Take the six spherical components from the user
print("\nEnter components of Vector A:")
k1 = float(input("k1 (a_r component)     = "))
k2 = float(input("k2 (a_theta component) = "))
k3 = float(input("k3 (a_phi component)   = "))

print("\nEnter components of Vector B:")
k4 = float(input("k4 (a_r component)     = "))
k5 = float(input("k5 (a_theta component) = "))
k6 = float(input("k6 (a_phi component)   = "))

# Store the vectors using their spherical-basis components
A = np.array([k1, k2, k3])
B = np.array([k4, k5, k6])

# Calculate the cross-product components manually
Cr = k2 * k6 - k3 * k5
Ctheta = k3 * k4 - k1 * k6
Cphi = k1 * k5 - k2 * k4

C = np.array([Cr, Ctheta, Cphi])

# Magnitude of the resultant vector
magnitude = np.linalg.norm(C)

# Orthogonality verification
dot_A_C = np.dot(A, C)
dot_B_C = np.dot(B, C)

# Display results
print("\n==============================================")
print(" RESULT")
print("==============================================")

print(f"\nVector A = {A}")
print(f"Vector B = {B}")

print("\nA x B =")
print(f"{Cr:.3f} a_r + {Ctheta:.3f} a_theta + {Cphi:.3f} a_phi")

print("\nResultant Components:")
print(f"Cr      = {Cr:.3f}")
print(f"Ctheta  = {Ctheta:.3f}")
print(f"Cphi    = {Cphi:.3f}")

print(f"\nMagnitude of A x B = {magnitude:.3f}")

print("\nVerification:")
print(f"A . (A x B) = {dot_A_C:.6f}")
print(f"B . (A x B) = {dot_B_C:.6f}")

print("\nCalculation completed successfully.")

# --------------------------------------------------
# PLOT THE USER-ENTERED VECTORS
# --------------------------------------------------

import matplotlib.pyplot as plt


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


# --------------------------------------------------
# INPUT SPHERICAL ORIENTATION ANGLES
# --------------------------------------------------

print("\nEnter spherical orientation angles:")

theta_deg = float(input("Enter theta (degrees): "))
phi_deg = float(input("Enter phi (degrees): "))

A_cart = spherical_to_cartesian(
    k1, k2, k3, theta_deg, phi_deg
)

B_cart = spherical_to_cartesian(
    k4, k5, k6, theta_deg, phi_deg
)

C_cart = spherical_to_cartesian(
    Cr, Ctheta, Cphi, theta_deg, phi_deg
)


# Create 3D plot
fig = plt.figure(figsize=(9, 7))
ax = fig.add_subplot(111, projection="3d")


def draw_vector(vector, color, label, width=2.5):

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
        label=label
    )


# Vector colors
draw_vector(A_cart, "blue", "Vector A")
draw_vector(B_cart, "green", "Vector B")
draw_vector(C_cart, "red", "A × B", 3.5)


# Origin
ax.scatter(0, 0, 0, color="black", s=50)
ax.text(0, 0, 0, " O", fontweight="bold")


# Find suitable common scale
all_vectors = np.vstack([
    A_cart,
    B_cart,
    C_cart
])

limit = np.max(np.abs(all_vectors))

if limit < 1:
    limit = 1

limit = limit * 1.35

ax.set_xlim(-limit, limit)
ax.set_ylim(-limit, limit)
ax.set_zlim(-limit, limit)

ax.set_box_aspect((1, 1, 1))

ax.set_xlabel("X")
ax.set_ylabel("Y")
ax.set_zlabel("Z")

ax.set_title(
    "3D Visualization of User-Entered Vectors\n"
    f"θ = {theta_deg}°, φ = {phi_deg}°"
)

ax.legend()
ax.grid(True)

ax.view_init(elev=22, azim=-55)

plt.show()
