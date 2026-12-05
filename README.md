# 3D Vector Cross Product in Spherical Coordinates

**A Python-Based Calculation and 3D Visualization Project**

---

## Project Information

| Detail | Information |
|---|---|
| Project Title | 3D Vector Cross Product in Spherical Coordinates |
| Course | Electromagnetic Waves |
| Institute | Indian Institute of Technology Indore |
| Department | Electrical Engineering |
| Project Guide | Dr. Rinky Chopra |
| Project Guide | Dr. Saptrishi Ghosh |

## Submitted By

| Student Name | Roll Number |
|---|---|
| Savita Meena | 240002068 |
| Ankita Yadav | 240002009 |

---

## 1. Project Overview

This project focuses on the mathematical computation and three-dimensional visualization of the cross product of two vectors expressed in spherical coordinates.

The application allows users to enter the spherical components of two vectors, calculate their cross product, determine its magnitude, and verify its orthogonality with the original vectors.

A Python-based graphical user interface (GUI) has been developed to provide interactive visualization in both spherical and Cartesian views.

## 2. Mathematical Formulation

## 2. Mathematical Formulation

Consider two vectors expressed in the spherical coordinate system:

**Vector A:**

$$
\mathbf{A}=k_1\hat{a}_r+k_2\hat{a}_\theta+k_3\hat{a}_\phi
$$

**Vector B:**

$$
\mathbf{B}=k_4\hat{a}_r+k_5\hat{a}_\theta+k_6\hat{a}_\phi
$$

The cross product of the two vectors is defined as:

$$
\mathbf{C}=\mathbf{A}\times\mathbf{B}
$$

Using the cross-product properties of the spherical unit vectors, the resultant vector is obtained as:

$$
\mathbf{C}=C_r\hat{a}_r+C_\theta\hat{a}_\theta+C_\phi\hat{a}_\phi
$$

where the spherical components are:

$$
\boxed{C_r=k_2k_6-k_3k_5}
$$

$$
\boxed{C_\theta=k_3k_4-k_1k_6}
$$

$$
\boxed{C_\phi=k_1k_5-k_2k_4}
$$

### Magnitude of the Resultant Vector

The magnitude of the cross-product vector is calculated as:

$$
\boxed{
|\mathbf{C}|=
\sqrt{C_r^2+C_\theta^2+C_\phi^2}
}
$$

### Orthogonality Property

The cross product of two vectors is perpendicular to both the original vectors. Therefore, the following conditions hold:

$$
\boxed{\mathbf{A}\cdot\mathbf{C}=0}
$$

$$
\boxed{\mathbf{B}\cdot\mathbf{C}=0}
$$

These properties are also used to verify the correctness of the numerical calculations in the project.

## 3. Project Objectives

- To implement the cross-product calculation using spherical-coordinate components.
- To calculate the magnitude of the resultant vector.
- To verify the orthogonality of the resultant vector with both input vectors.
- To convert spherical vector components into Cartesian components for 3D plotting.
- To develop an interactive graphical user interface.
- To visualize vectors and their resultant in spherical and Cartesian views.

## 4. Key Features

- User input for six spherical vector components.
- User-selectable spherical orientation angles in the GUI.
- Automatic cross-product calculation.
- Resultant vector magnitude calculation.
- Orthogonality verification.
- Interactive 3D spherical visualization.
- Cartesian visualization for comparison.
- Reference vector plotting for numerical examples.

## 5. Technologies and Libraries Used

| Technology | Purpose |
|---|---|
| Python | Main programming language |
| NumPy | Numerical calculations and vector operations |
| Matplotlib | 3D plotting and visualization |
| Tkinter | Graphical user interface |

## 6. Repository Structure

The repository contains the following folders and files:

- **Code/** – Contains the Python source code, including the main calculation program, GUI implementation, and vector plotting program.
- **Plots_&_Test_Results/** – Contains screenshots of numerical verification, reference vector plots, GUI inputs, spherical visualization, and Cartesian visualization.
- **Final_Report.pdf** – Complete project report documenting the mathematical derivation, implementation, testing, and results.

## 7. How to Run the Project

### Prerequisites

- Python 3 installed on the system.
- Required Python libraries: NumPy and Matplotlib.
- Tkinter (included with most standard Python installations).

### Install Dependencies

```bash
pip install numpy matplotlib
```

### Run the Graphical User Interface

Navigate to the `Code` directory and execute:

```bash
python gui.py
```

Enter the vector components and visualization angles in the GUI, select the desired plot mode, and click **Calculate & Plot**.

### Run the Numerical Calculation

To execute the terminal-based calculation program:

```bash
python main.py
```

## 8. Testing and Results

The project was tested using numerical vector inputs and visual verification.

The **Plots_&_Test_Results/** folder contains:

- Numerical calculation output.
- Reference vector plot.
- GUI input window.
- Spherical coordinate visualization.
- Cartesian coordinate visualization.

The numerical verification includes checking the calculated cross product, its magnitude, and the orthogonality conditions:

\[
\mathbf A\cdot(\mathbf A\times\mathbf B)=0
\]

\[
\mathbf B\cdot(\mathbf A\times\mathbf B)=0
\]

## 9. References

1. Engineering Electromagnetics – Textbook, Example 1-5, used for reference vector cross-product calculations.
2. NumPy Documentation – https://numpy.org/doc/
3. Matplotlib Documentation – https://matplotlib.org/stable/
4. Python Documentation – https://docs.python.org/3/

## 10. Acknowledgement

We sincerely thank **Dr. Rinky Chopra** and **Dr. Saptrishi Ghosh** for their guidance and support throughout this project.

We also acknowledge the resources and documentation that helped us implement the mathematical calculations and graphical visualizations.

---

**Indian Institute of Technology Indore**  
**Department of Electrical Engineering**

- Savita Meena
- Ankita Yadav

