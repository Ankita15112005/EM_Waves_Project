
import tkinter as tk
from tkinter import ttk, messagebox
import numpy as np
import matplotlib
matplotlib.use("TkAgg")
import matplotlib.pyplot as plt
from matplotlib.lines import Line2D


# ==========================================================
# 1. MAIN WINDOW
# ==========================================================

root = tk.Tk()
root.title("Spherical Vector Cross Product Visualizer")
root.geometry("1100x850")
root.minsize(950, 750)

style = ttk.Style()
style.configure("Title.TLabel", font=("Arial", 19, "bold"))
style.configure("Heading.TLabel", font=("Arial", 13, "bold"))


# ==========================================================
# 2. TITLE
# ==========================================================

ttk.Label(
    root,
    text="3D Vector Cross Product in Spherical Coordinates",
    style="Title.TLabel"
).pack(pady=(18, 5))

ttk.Label(
    root,
    text="Enter the spherical components of vectors A and B"
).pack(pady=(0, 15))


# ==========================================================
# 3. VECTOR INPUTS
# ==========================================================

input_frame = ttk.LabelFrame(
    root,
    text="Vector Components",
    padding=18
)
input_frame.pack(padx=30, pady=8, fill="x")


# Vector A

ttk.Label(
    input_frame,
    text="Vector A",
    style="Heading.TLabel"
).grid(row=0, column=0, columnspan=2, pady=10)

ttk.Label(input_frame, text="k1 (a_r)").grid(
    row=1, column=0, padx=10, pady=6, sticky="e"
)
k1_entry = ttk.Entry(input_frame, width=18)
k1_entry.grid(row=1, column=1, padx=10, pady=6)

ttk.Label(input_frame, text="k2 (a_theta)").grid(
    row=2, column=0, padx=10, pady=6, sticky="e"
)
k2_entry = ttk.Entry(input_frame, width=18)
k2_entry.grid(row=2, column=1, padx=10, pady=6)

ttk.Label(input_frame, text="k3 (a_phi)").grid(
    row=3, column=0, padx=10, pady=6, sticky="e"
)
k3_entry = ttk.Entry(input_frame, width=18)
k3_entry.grid(row=3, column=1, padx=10, pady=6)


# Vector B

ttk.Label(
    input_frame,
    text="Vector B",
    style="Heading.TLabel"
).grid(row=0, column=3, columnspan=2, pady=10)

ttk.Label(input_frame, text="k4 (a_r)").grid(
    row=1, column=3, padx=10, pady=6, sticky="e"
)
k4_entry = ttk.Entry(input_frame, width=18)
k4_entry.grid(row=1, column=4, padx=10, pady=6)

ttk.Label(input_frame, text="k5 (a_theta)").grid(
    row=2, column=3, padx=10, pady=6, sticky="e"
)
k5_entry = ttk.Entry(input_frame, width=18)
k5_entry.grid(row=2, column=4, padx=10, pady=6)

ttk.Label(input_frame, text="k6 (a_phi)").grid(
    row=3, column=3, padx=10, pady=6, sticky="e"
)
k6_entry = ttk.Entry(input_frame, width=18)
k6_entry.grid(row=3, column=4, padx=10, pady=6)


# ==========================================================
# 4. VISUALIZATION ANGLES
# ==========================================================

orientation_frame = ttk.LabelFrame(
    root,
    text="Visualization Orientation",
    padding=15
)
orientation_frame.pack(padx=30, pady=10, fill="x")

ttk.Label(
    orientation_frame,
    text="Theta (degrees)"
).grid(row=0, column=0, padx=10)

theta_entry = ttk.Entry(orientation_frame, width=12)
theta_entry.grid(row=0, column=1, padx=10)
theta_entry.insert(0, "45")

ttk.Label(
    orientation_frame,
    text="Phi (degrees)"
).grid(row=0, column=2, padx=10)

phi_entry = ttk.Entry(orientation_frame, width=12)
phi_entry.grid(row=0, column=3, padx=10)
phi_entry.insert(0, "45")


# ==========================================================
# 5. SPHERICAL TO CARTESIAN CONVERSION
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
# 6. COLOURFUL 3D GRAPH
# ==========================================================


def plot_vectors(A_sph, B_sph, C_sph, theta_deg, phi_deg):

    import numpy as np
    import matplotlib.pyplot as plt
    from matplotlib.lines import Line2D

    A = np.array(spherical_to_cartesian(*A_sph, theta_deg, phi_deg))
    B = np.array(spherical_to_cartesian(*B_sph, theta_deg, phi_deg))
    C = np.array(spherical_to_cartesian(*C_sph, theta_deg, phi_deg))

    mag_A = np.linalg.norm(A)
    mag_B = np.linalg.norm(B)
    mag_C = np.linalg.norm(C)

    # Actual angle between A and B
    if mag_A > 0 and mag_B > 0:
        angle_AOB = np.degrees(np.arccos(
            np.clip(np.dot(A, B) / (mag_A * mag_B), -1, 1)
        ))
    else:
        angle_AOB = float("nan")

    # Actual angle between A and C
    if mag_A > 0 and mag_C > 0:
        angle_AOC = np.degrees(np.arccos(
            np.clip(np.dot(A, C) / (mag_A * mag_C), -1, 1)
        ))
    else:
        angle_AOC = float("nan")

    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor("#FAFCFF")

    ax = fig.add_axes([0.04, 0.10, 0.60, 0.80], projection="3d")
    panel = fig.add_axes([0.69, 0.08, 0.29, 0.84])
    panel.axis("off")

    # Find suitable equal axis limits
    max_value = max(
        np.max(np.abs(A)),
        np.max(np.abs(B)),
        np.max(np.abs(C)),
        1
    )
    limit = max_value * 1.45

    # Draw three vectors
    vectors = [
        (A, "Vector A", "royalblue"),
        (B, "Vector B", "seagreen"),
        (C, "A × B", "red")
    ]

    for V, name, color in vectors:
        if np.linalg.norm(V) > 0:
            ax.quiver(
                0, 0, 0,
                V[0], V[1], V[2],
                color=color,
                linewidth=3,
                arrow_length_ratio=0.12
            )

            direction = V / np.linalg.norm(V)
            p = V + direction * max_value * 0.12

            ax.text(
                p[0], p[1], p[2],
                name,
                color=color,
                fontsize=10,
                fontweight="bold"
            )

    ax.scatter(0, 0, 0, color="black", s=40)
    ax.text(0, 0, 0, " O", fontsize=11, fontweight="bold")

    ax.set_xlim(-limit, limit)
    ax.set_ylim(-limit, limit)
    ax.set_zlim(-limit, limit)

    ax.set_xlabel("X-axis", labelpad=10)
    ax.set_ylabel("Y-axis", labelpad=10)
    ax.set_zlabel("Z-axis", labelpad=10)

    ax.set_title(
        "3D VECTOR CROSS PRODUCT",
        fontsize=17,
        fontweight="bold",
        pad=20
    )

    ax.view_init(elev=25, azim=-55)
    ax.set_box_aspect((1, 1, 1))
    ax.grid(True, alpha=0.35)

    legend = [
        Line2D([0], [0], color="royalblue", lw=3, label="Vector A"),
        Line2D([0], [0], color="seagreen", lw=3, label="Vector B"),
        Line2D([0], [0], color="red", lw=3, label="A × B")
    ]
    ax.legend(handles=legend, loc="upper left")

    # Side panel helper functions
    def heading(y, title):
        panel.text(
            0.02, y, title,
            fontsize=12,
            fontweight="bold",
            transform=panel.transAxes
        )

    def line(y, value, color="black", size=9):
        panel.text(
            0.04, y, value,
            fontsize=size,
            color=color,
            transform=panel.transAxes
        )

    # 1. Spherical orientation
    heading(0.96, "SPHERICAL ORIENTATION")
    line(0.90, f"θ = {theta_deg:.2f}°  Polar angle", "magenta", 10)
    line(0.85, "Measured from +Z axis")
    line(0.79, f"φ = {phi_deg:.2f}°  Azimuth angle", "darkorange", 10)
    line(0.74, "Measured in XY plane from +X")

    # 2. Actual vector angles
    heading(0.66, "ANGLE RELATIONSHIPS")
    line(0.60, f"∠AOB = {angle_AOB:.2f}°", "royalblue", 11)
    line(0.55, "Angle between A and B")
    line(0.49, f"∠AOC = {angle_AOC:.2f}°", "red", 11)
    line(0.44, "Angle between A and A × B")

    # 3. Spherical components
    heading(0.36, "SPHERICAL COMPONENTS")
    line(0.30, f"A = ({A_sph[0]:.2f}, {A_sph[1]:.2f}, {A_sph[2]:.2f})", "royalblue")
    line(0.25, f"B = ({B_sph[0]:.2f}, {B_sph[1]:.2f}, {B_sph[2]:.2f})", "seagreen")
    line(0.20, f"A × B = ({C_sph[0]:.2f}, {C_sph[1]:.2f}, {C_sph[2]:.2f})", "red")
    line(0.15, f"|A × B| = {mag_C:.4f}", "black", 11)

    # 4. Cartesian endpoints
    heading(0.09, "CARTESIAN ENDPOINTS")
    line(0.045, f"A: ({A[0]:.2f}, {A[1]:.2f}, {A[2]:.2f})", "royalblue", 8)
    line(0.005, f"B: ({B[0]:.2f}, {B[1]:.2f}, {B[2]:.2f})", "seagreen", 8)

    fig.text(
        0.71, 0.035,
        f"C: ({C[0]:.2f}, {C[1]:.2f}, {C[2]:.2f})",
        fontsize=8,
        color="red"
    )

    plt.show()

# ==========================================================
# 7. CALCULATE BUTTON
# ==========================================================

def calculate():

    try:
        values = [
            float(k1_entry.get()),
            float(k2_entry.get()),
            float(k3_entry.get()),
            float(k4_entry.get()),
            float(k5_entry.get()),
            float(k6_entry.get())
        ]

        if not np.all(np.isfinite(values)):
            raise ValueError("Enter finite numerical values.")

        theta_deg = float(theta_entry.get())
        phi_deg = float(phi_entry.get())

        if not np.isfinite(theta_deg) or not np.isfinite(phi_deg):
            raise ValueError("Angles must be finite numbers.")

        if not 0 <= theta_deg <= 180:
            raise ValueError("Theta must be between 0 and 180 degrees.")

        if not 0 <= phi_deg <= 360:
            raise ValueError("Phi must be between 0 and 360 degrees.")

        k1, k2, k3, k4, k5, k6 = values

        A_sph = np.array([k1, k2, k3])
        B_sph = np.array([k4, k5, k6])

        # Cross product in spherical components
        Cr = k2 * k6 - k3 * k5
        Ctheta = k3 * k4 - k1 * k6
        Cphi = k1 * k5 - k2 * k4

        C_sph = np.array([Cr, Ctheta, Cphi])

        magnitude = np.linalg.norm(C_sph)

        dot_A_C = np.dot(A_sph, C_sph)
        dot_B_C = np.dot(B_sph, C_sph)

        result_text = (
            "VECTOR A\n"
            f"A = ({k1:.3f}, {k2:.3f}, {k3:.3f})\n\n"

            "VECTOR B\n"
            f"B = ({k4:.3f}, {k5:.3f}, {k6:.3f})\n\n"

            "CROSS PRODUCT\n"
            f"A x B = ({Cr:.3f}, {Ctheta:.3f}, {Cphi:.3f})\n\n"

            f"Magnitude |A x B| = {magnitude:.4f}\n\n"

            "ORTHOGONALITY VERIFICATION\n"
            f"A . (A x B) = {dot_A_C:.6f}\n"
            f"B . (A x B) = {dot_B_C:.6f}\n"
        )

        result_label.config(text=result_text)

        # Generate graph from the same entered values
        plot_vectors(
            A_sph,
            B_sph,
            C_sph,
            theta_deg,
            phi_deg
        )

    except ValueError as error:
        messagebox.showerror(
            "Invalid Input",
            str(error) if str(error) else
            "Please enter valid numbers in all input boxes."
        )

    except Exception as error:
        messagebox.showerror(
            "Application Error",
            f"An error occurred:\n{error}"
        )


# ==========================================================
# 8. RESET BUTTON
# ==========================================================

def reset():

    entries = [
        k1_entry, k2_entry, k3_entry,
        k4_entry, k5_entry, k6_entry
    ]

    for entry in entries:
        entry.delete(0, tk.END)

    theta_entry.delete(0, tk.END)
    theta_entry.insert(0, "45")

    phi_entry.delete(0, tk.END)
    phi_entry.insert(0, "45")

    result_label.config(
        text="Enter k1 to k6 and click Calculate & Plot."
    )


# ==========================================================
# 9. BUTTONS
# ==========================================================

button_frame = ttk.Frame(root)
button_frame.pack(pady=12)

ttk.Button(
    button_frame,
    text="Calculate & Plot",
    command=calculate
).grid(row=0, column=0, padx=12)

ttk.Button(
    button_frame,
    text="Reset",
    command=reset
).grid(row=0, column=1, padx=12)


# ==========================================================
# 10. RESULT AREA
# ==========================================================

result_frame = ttk.LabelFrame(
    root,
    text="Calculation Results",
    padding=12
)

result_frame.pack(
    padx=30,
    pady=8,
    fill="both",
    expand=True
)

result_label = ttk.Label(
    result_frame,
    text="Enter k1 to k6 and click Calculate & Plot.",
    font=("Consolas", 10),
    justify="left"
)

result_label.pack(
    anchor="nw",
    padx=10,
    pady=8
)


# ==========================================================
# 11. START APPLICATION
# ==========================================================

root.mainloop()
