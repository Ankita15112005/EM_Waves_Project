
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

# Select which coordinate view to display.
plot_mode_frame = ttk.LabelFrame(root, text="Plot Display Mode", padding=10)
plot_mode_frame.pack(padx=30, pady=(0, 10), fill="x")
plot_mode_var = tk.StringVar(value="Spherical View")

ttk.Radiobutton(
    plot_mode_frame,
    text="Spherical View",
    variable=plot_mode_var,
    value="Spherical View"
).pack(side="left", padx=25)

ttk.Radiobutton(
    plot_mode_frame,
    text="Cartesian View",
    variable=plot_mode_var,
    value="Cartesian View"
).pack(side="left", padx=25)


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


def plot_vectors(A_sph, B_sph, C_sph, theta_deg, phi_deg, plot_mode="Spherical View"):

    A = np.array(spherical_to_cartesian(*A_sph, theta_deg, phi_deg))
    B = np.array(spherical_to_cartesian(*B_sph, theta_deg, phi_deg))
    C = np.array(spherical_to_cartesian(*C_sph, theta_deg, phi_deg))

    mag_A = np.linalg.norm(A)
    mag_B = np.linalg.norm(B)
    mag_C = np.linalg.norm(C)

    if mag_A > 0 and mag_B > 0:
        angle_AOB = np.degrees(np.arccos(
            np.clip(np.dot(A, B) / (mag_A * mag_B), -1, 1)
        ))
    else:
        angle_AOB = float("nan")

    if mag_A > 0 and mag_C > 0:
        angle_AOC = np.degrees(np.arccos(
            np.clip(np.dot(A, C) / (mag_A * mag_C), -1, 1)
        ))
    else:
        angle_AOC = float("nan")

    fig = plt.figure(figsize=(16, 10))
    fig.patch.set_facecolor("#FAFCFF")
    ax = fig.add_axes([0.035, 0.09, 0.64, 0.83], projection="3d")
    panel = fig.add_axes([0.70, 0.07, 0.28, 0.87])
    panel.axis("off")

    max_vector = max(np.max(np.abs(A)), np.max(np.abs(B)),
                     np.max(np.abs(C)), 1.0)
    sphere_radius = max(1.0, max_vector * 0.42)
    basis_length = sphere_radius * 0.34

    # ------------------------------------------------------
    # SPHERICAL VIEW: sphere, point M, r, theta, phi and basis
    # ------------------------------------------------------
    theta = np.radians(theta_deg)
    phi = np.radians(phi_deg)

    ar_hat = np.array([
        np.sin(theta) * np.cos(phi),
        np.sin(theta) * np.sin(phi),
        np.cos(theta)
    ])
    atheta_hat = np.array([
        np.cos(theta) * np.cos(phi),
        np.cos(theta) * np.sin(phi),
        -np.sin(theta)
    ])
    aphi_hat = np.array([-np.sin(phi), np.cos(phi), 0.0])

    if plot_mode == "Spherical View":
        # Transparent spherical surface
        u = np.linspace(0, 2 * np.pi, 60)
        v = np.linspace(0, np.pi, 35)
        U, V = np.meshgrid(u, v)
        Xs = sphere_radius * np.sin(V) * np.cos(U)
        Ys = sphere_radius * np.sin(V) * np.sin(U)
        Zs = sphere_radius * np.cos(V)
        ax.plot_surface(Xs, Ys, Zs, color="lightskyblue",
                        alpha=0.075, linewidth=0, shade=False)

        # Longitude and latitude guide curves
        for lon in np.linspace(0, 2*np.pi, 9)[:-1]:
            vv = np.linspace(0, np.pi, 100)
            ax.plot(sphere_radius*np.sin(vv)*np.cos(lon),
                    sphere_radius*np.sin(vv)*np.sin(lon),
                    sphere_radius*np.cos(vv),
                    color="steelblue", alpha=0.34, linewidth=0.8)
        for lat in np.radians([-60, -30, 0, 30, 60]):
            uu = np.linspace(0, 2*np.pi, 140)
            rr = sphere_radius * np.cos(lat)
            zz = sphere_radius * np.sin(lat)
            ax.plot(rr*np.cos(uu), rr*np.sin(uu),
                    np.full_like(uu, zz),
                    color="steelblue", alpha=0.34, linewidth=0.8)

        # Point M and radial vector r = OM
        M = sphere_radius * ar_hat
        ax.plot([0, M[0]], [0, M[1]], [0, M[2]],
                color="dimgray", linestyle="--", linewidth=2.0,
                label="Radial vector r")
        ax.scatter(*M, color="black", s=38, depthshade=False)
        ax.text(*(M * 1.07), "M", color="black",
                fontsize=11, fontweight="bold")

        # Phi arc in XY plane: +X towards projection of OM
        arc_radius = sphere_radius * 0.43
        phi_values = np.linspace(0, phi, 70)
        ax.plot(arc_radius*np.cos(phi_values),
                arc_radius*np.sin(phi_values),
                np.zeros_like(phi_values),
                color="darkorange", linewidth=2.5)
        phi_mid = phi / 2
        ax.text(arc_radius*1.12*np.cos(phi_mid),
                arc_radius*1.12*np.sin(phi_mid),
                0.02*sphere_radius, "φ",
                color="darkorange", fontsize=13, fontweight="bold")

        # Theta arc in the meridian plane, from +Z towards OM
        theta_values = np.linspace(0, theta, 70)
        theta_arc_r = sphere_radius * 0.43
        ax.plot(theta_arc_r*np.sin(theta_values)*np.cos(phi),
                theta_arc_r*np.sin(theta_values)*np.sin(phi),
                theta_arc_r*np.cos(theta_values),
                color="magenta", linewidth=2.5)
        theta_mid = theta / 2
        ax.text(theta_arc_r*1.12*np.sin(theta_mid)*np.cos(phi),
                theta_arc_r*1.12*np.sin(theta_mid)*np.sin(phi),
                theta_arc_r*1.12*np.cos(theta_mid),
                "θ", color="magenta", fontsize=13, fontweight="bold")

        # Local spherical unit vectors start at M, not at origin
        for unit_vector, label, color in [
            (ar_hat, "a_r", "darkorange"),
            (atheta_hat, "a_theta", "darkviolet"),
            (aphi_hat, "a_phi", "darkcyan")
        ]:
            ax.quiver(M[0], M[1], M[2],
                      *(unit_vector * basis_length),
                      color=color, linewidth=2.3,
                      arrow_length_ratio=0.22)
            tip = M + unit_vector * basis_length
            ax.text(*tip, label, color=color,
                    fontsize=9, fontweight="bold")

    # ------------------------------------------------------
    # Main vectors: A and B are references; A x B is focus
    # All three vectors originate at O
    # ------------------------------------------------------
    vector_specs = [
        (A, "Vector A", "royalblue", 1.8, 0.10),
        (B, "Vector B", "seagreen", 1.8, 0.10),
        (C, "A × B (Resultant)", "red", 4.5, 0.15)
    ]

    for vector, name, color, width, arrow_ratio in vector_specs:
        if np.linalg.norm(vector) > 1e-10:
            ax.quiver(0, 0, 0, vector[0], vector[1], vector[2],
                      color=color, linewidth=width,
                      arrow_length_ratio=arrow_ratio)
            direction = vector / np.linalg.norm(vector)
            label_point = vector + direction * max_vector * 0.07
            ax.text(*label_point, name, color=color,
                    fontsize=10 if color == "red" else 9,
                    fontweight="bold" if color == "red" else "normal")

    # Origin and global reference axes
    ax.scatter(0, 0, 0, color="black", s=45, depthshade=False)
    ax.text(0, 0, 0, " O", fontsize=11, fontweight="bold")
    axis_len = max_vector * 0.82
    ax.quiver(0, 0, 0, axis_len, 0, 0, color="gray",
              alpha=0.45, arrow_length_ratio=0.06)
    ax.quiver(0, 0, 0, 0, axis_len, 0, color="gray",
              alpha=0.45, arrow_length_ratio=0.06)
    ax.quiver(0, 0, 0, 0, 0, axis_len, color="gray",
              alpha=0.45, arrow_length_ratio=0.06)

    # Bounds include both the vector arrows and spherical construction
    plot_extent = max(max_vector * 1.30,
                      sphere_radius * 1.85 if plot_mode == "Spherical View" else 0)
    ax.set_xlim(-plot_extent, plot_extent)
    ax.set_ylim(-plot_extent, plot_extent)
    ax.set_zlim(-plot_extent, plot_extent)
    ax.set_box_aspect((1, 1, 1))
    ax.set_xlabel("X-axis")
    ax.set_ylabel("Y-axis")
    ax.set_zlabel("Z-axis")
    ax.view_init(elev=23, azim=-55)
    ax.grid(True, alpha=0.25)

    graph_title = ("SPHERICAL COORDINATE VIEW: A × B"
                   if plot_mode == "Spherical View"
                   else "CARTESIAN VIEW: VECTOR CROSS PRODUCT")
    ax.set_title(graph_title, fontsize=14, fontweight="bold", pad=18)

    legend_handles = [
        Line2D([0], [0], color="royalblue", lw=2, label="Vector A"),
        Line2D([0], [0], color="seagreen", lw=2, label="Vector B"),
        Line2D([0], [0], color="red", lw=4, label="A × B resultant")
    ]
    if plot_mode == "Spherical View":
        legend_handles.extend([
            Line2D([0], [0], color="steelblue", lw=1, label="Spherical grid"),
            Line2D([0], [0], color="dimgray", lw=2, ls="--", label="r = OM"),
            Line2D([0], [0], color="darkorange", lw=2, label="a_r / φ"),
            Line2D([0], [0], color="darkviolet", lw=2, label="a_theta"),
            Line2D([0], [0], color="darkcyan", lw=2, label="a_phi")
        ])
    ax.legend(handles=legend_handles, loc="upper left", fontsize=8)

    # Information panel
    def heading(y, title):
        panel.text(0.02, y, title, fontsize=11.5,
                   fontweight="bold", transform=panel.transAxes)

    def line(y, value, color="black", size=8.5, weight="normal"):
        panel.text(0.04, y, value, fontsize=size, color=color,
                   fontweight=weight, transform=panel.transAxes)

    heading(0.96, "SPHERICAL ORIENTATION")
    line(0.90, f"θ = {theta_deg:.2f}°  (from +Z)", "magenta", 9)
    line(0.85, f"φ = {phi_deg:.2f}°  (from +X in XY)", "darkorange", 9)

    heading(0.77, "RESULTANT VECTOR")
    line(0.71, f"A × B = ({C_sph[0]:.2f}, {C_sph[1]:.2f}, {C_sph[2]:.2f})",
         "red", 9.5, "bold")
    line(0.65, f"|A × B| = {mag_C:.4f}", "red", 10, "bold")

    heading(0.56, "SPHERICAL COMPONENTS")
    line(0.50, f"A = ({A_sph[0]:.2f}, {A_sph[1]:.2f}, {A_sph[2]:.2f})",
         "royalblue")
    line(0.45, f"B = ({B_sph[0]:.2f}, {B_sph[1]:.2f}, {B_sph[2]:.2f})",
         "seagreen")
    line(0.39, "C = A × B is perpendicular to A and B", "black", 8)

    heading(0.30, "ANGLE RELATIONSHIPS")
    line(0.24, f"∠AOB = {angle_AOB:.2f}°", "royalblue")
    line(0.19, f"∠AOC = {angle_AOC:.2f}°", "red")

    heading(0.10, "CARTESIAN ENDPOINTS")
    line(0.045, f"C = ({C[0]:.2f}, {C[1]:.2f}, {C[2]:.2f})", "red", 8)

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
            phi_deg,
            plot_mode_var.get()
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
    plot_mode_var.set("Spherical View")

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
