import utils
from pathlib import Path

def main():
    # Design specifications
    f0 = 2.45e9         # Center frequency (Hz)
    er = 4.5            # Relative permittivity of substrate
    h = 1.6e-3          # Substrate thickness (m)
    z0 = 50             # Characteristic impedance
    g = 0.0005          # Inset gap (m)
    l_external = 10e-3  # External feed line length (m)
    h_factor = 3  # Dimensionless ground plane margin scaling factor

    # Calculations
    w = utils.initial_patch_width(f0, er)
    lambda_0 = utils.free_space_wavelength(f0)
    epsilon_eff = utils.epsilon_effective(w, er, h)
    l, l_eff, delta_l = utils.physical_patch_length(f0, w, h, epsilon_eff)
    w_feed = utils.microstrip_feed_width(z0, er, h)
    r_edge, g1, g12 = utils.patch_edge_resistance(f0, w, l)
    y0 = utils.inset_feed_depth(l, r_edge, z0)
    w_notch = utils.total_notch_width(g, w_feed)
    l_feed = utils.total_feed_length(l_external, y0)
    margin, w_g, l_g = utils.ground_plane_dimensions(h, h_factor, w, l, l_external)
    vertices = utils.patch_polygon_coordinates(w, l, w_feed, w_notch, y0, l_external)
    vertices_g = utils.ground_polygon_coordinates(l_external, w_g, l_g)

    # Results
    results = [
        ("Free-space wavelength", lambda_0 * 1000, "mm"),
        ("Initial patch width", w * 1000, "mm"),
        ("Effective relative permittivity", epsilon_eff, "-"),
        ("Effective patch length", l_eff * 1000, "mm"),
        ("Length extension per edge", delta_l * 1000, "mm"),
        ("Physical patch length", l * 1000, "mm"),
        ("Feed line width", w_feed * 1000, "mm"),
        ("Edge input resistance", r_edge, "Ω"),
        ("Individual-slot conductance", g1 * 1000, "mS"),
        ("Mutual-slot conductance", g12 * 1000, "mS"),
        ("Inset feed depth", y0 * 1000, "mm"),
        ("Total notch width", w_notch * 1000, "mm"),
        ("Total feed line length", l_feed * 1000, "mm"),
        ("Ground plane margin", margin * 1000, "mm"),
        ("Ground plane width", w_g * 1000, "mm"),
        ("Ground plane length", l_g * 1000, "mm"),
    ]

    # print("\nMICROSTRIP PATCH ANTENNA - ANALYTICAL RESULTS")
    # print("=" * 55)
    # print(f"{'Parameter':<35} {'Value':>10} {'Unit':<6}")
    # print("-" * 55)

    # for parameter, value, unit in results:
    #     precision = 4 if unit == "mS" else 2
    #     print(f"{parameter:<35} {value:>10.{precision}f} {unit:<6}")

    # print("=" * 55)

    # print("\nPATCH POLYGON COORDINATES")
    # print("=" * 40)
    # print(f"{'Vertex':<10} {'X (mm)':>12} {'Y (mm)':>12}")
    # print("-" * 40)
    # for i, (x, y) in enumerate(vertices, start=1):
    #     print(f"{i:<10} {x * 1000:>12.4f} {y * 1000:>12.4f}")
    # print("=" * 40)

    output_dir = Path(__file__).resolve().parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    with open(output_dir / "patch_coordinates.txt", "w") as file:
        for x, y in vertices:
            file.write(f"{x * 1000:.4f}, {y * 1000:.4f}\n")

    print("\nGROUND POLYGON COORDINATES")
    print("=" * 40)
    print(f"{'Vertex':<10} {'X (mm)':>12} {'Y (mm)':>12}")
    print("-" * 40)
    for i, (x, y) in enumerate(vertices_g, start=1):
        print(f"{i:<10} {x * 1000:>12.4f} {y * 1000:>12.4f}")
    print("=" * 40)

    output_dir = Path(__file__).resolve().parent.parent / "outputs"
    output_dir.mkdir(exist_ok=True)
    with open(output_dir / "ground_coordinates.txt", "w") as file:
        for x, y in vertices_g:
            file.write(f"{x * 1000:.4f}, {y * 1000:.4f}\n")

if __name__ == "__main__":
    main()