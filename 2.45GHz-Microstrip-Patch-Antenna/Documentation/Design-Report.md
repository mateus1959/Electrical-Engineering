In this project I design, simulate, fabricate, and characterize a 2.45 GHz microstrip patch antenna using electromagnetic simulation, Altium Designer, and vector network analyzer measurements.

# 1. Project Overview

## Practical Applications

Microstrip patch antennas are widely used in wireless communication systems because of their compact size, low weight, directional radiation characteristics, and ability to be integrated directly into PCBs.

The proposed 2.45 GHz antenna could be used in Wi-Fi applications where a directional wireless link is desirable to improve signal strength toward a specific access point or device.

Potential applications include integration with Wi-Fi transceivers, ESP32 development boards equipped with external antenna connectors, Bluetooth transceivers with compatible RF interfaces, and 2.4 GHz wireless telemetry systems.

## Specifications

| **Parameter**                      | **Design Requirement**       |
|------------------------------------|------------------------------|
| Antenna type                       | Rectangular microstrip patch |
| Center frequency                   | 2.45 GHz                     |
| Feed technique                     | Inset microstrip feed        |
| Input impedance                    | 50 Ω                         |
| PCB layers                         | 2                            |
| Substrate                          | FR-4, tentatively            |
| Connector                          | SMA                          |
| Magnitude of S₁₁ in dB at 2.45 GHz | \<= -10 dB                   |
| Polarization                       | Linear                       |
| Radiation direction                | Broadside                    |

# 2 Operating Principles

This antenna is basically made up of a rectangular metal (copper) patch which has the property of being able to radiate electromagnetic waves.

- Why does a rectangular metal patch radiate electromagnetic waves?

- Why does the patch length determine its resonant frequency?

- What is the purpose of the dielectric substrate? The purpose of the dielectric substrate is to create a nonconducting space between the two conducting copper regions, namely the strip and the ground plane.

- Why does the antenna require a ground plane? The ground plane provides a reference conductor and a return path for the RF current. Together with the radiating patch and dielectric substrate, it establishes the electromagnetic field configuration of the antenna

- Why does moving the feed point help achieve a 50 Ω input impedance?

# 3 Analytical Design

I select JLCPCB as the intended PCB manufacturer. According to its published [manufacturing specifications](https://jlcpcb.com/capabilities/pcb-capabilities/), its standard two-layer FR-4 PCB has a nominal relative permittivity of 4.5. This value is adopted for the preliminary analytical design and electromagnetic simulation, pending confirmation of the specific laminate's dielectric properties.

**Design inputs:** $`f_{0} = 2.45`$ GHz (target operating frequency); $`\varepsilon_{r} = 4.5`$ (substrate relative permittivity); $`h = 1.6`$ mm (substrate thickness); $`Z_{0} = 50`$ Ω (feed line characteristic impedance).

I select a characteristic impedance of 50 Ω for the microstrip feed line because it is the standard reference impedance used in most RF communication systems and measurement equipment, including vector network analyzers (VNAs).

Designing both the feed line and the antenna's input impedance to match this value minimizes signal reflections, improves power transfer, and ensures compatibility with standard 50 Ω RF equipment.<sup>1</sup>

## 3.a Initial patch width

The initial width of the rectangular microstrip patch antenna is estimated using:

``` math
W = \frac{c}{2f_{0}}\sqrt{\frac{2}{\varepsilon_{r} + 1}}
```

Where:

- $`W`$: Initial patch width (m).
- $`c`$: Speed of light in vacuum (299,792,458 m/s).
- $`f_{0}`$: Target operating frequency of the antenna (Hz).
- $`\varepsilon_{r}`$: Relative permittivity of the substrate (dimensionless).

**Calculated result:** 36.89 mm.

**Software implementation:** [utils.py — initial_patch_width()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L14-L17)

## 3.b Free-space wavelength

The free-space wavelength at the target operating frequency is calculated using:

``` math
\lambda_{0} = \frac{c}{f_{0}}
```

Where:

- $`\lambda_{0}`$: Free-space wavelength (m).
- $`c`$: Speed of light in vacuum (299,792,458 m/s).
- $`f_{0}`$: Target operating frequency of the antenna (Hz).

**Calculated result:** 122.36 mm.

**Software implementation:** [utils.py — free_space_wavelength()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L10-L12)

## 3.c Effective relative permittivity

The effective relative permittivity accounts for electric fields in both the substrate and air:

``` math
\varepsilon_{\mathrm{eff}} = \frac{\varepsilon_{r} + 1}{2} + \frac{\varepsilon_{r} - 1}{2\sqrt{1 + 12h/W}}
```

Where:

- $`\varepsilon_{\mathrm{eff}}`$: Effective relative permittivity (dimensionless).
- $`\varepsilon_{r}`$: Relative permittivity of the substrate (dimensionless).
- $`h`$: Substrate thickness (m).
- $`W`$: Initial patch width (m).

**Calculated result:** 4.17 (dimensionless).

**Software implementation:** [utils.py — epsilon_effective()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L19-L23)

## 3.d Physical patch length

The effective resonant patch length is first calculated. The physical length is then obtained by subtracting the length extensions associated with fringing fields at both radiating edges:

``` math
L_{\mathrm{eff}} = \frac{c}{2f_{0}\sqrt{\varepsilon_{\mathrm{eff}}}}
```

``` math
\Delta L = 0.412h\frac{\left( \varepsilon_{\mathrm{eff}} + 0.3 \right)(W/h + 0.264)}{\left( \varepsilon_{\mathrm{eff}} - 0.258 \right)(W/h + 0.8)}
```

``` math
L = L_{\mathrm{eff}} - 2\Delta L
```

Where:

- $`L`$: Physical patch length (m).
- $`L_{\mathrm{eff}}`$: Effective resonant patch length, including fringing (m).
- $`\Delta L`$: Equivalent length extension due to fringing at each radiating edge (m).
- $`c`$: Speed of light in vacuum (299,792,458 m/s).
- $`f_{0}`$: Target operating frequency of the antenna (Hz).
- $`\varepsilon_{\mathrm{eff}}`$: Effective relative permittivity (dimensionless).
- $`W`$: Initial patch width (m).
- $`h`$: Substrate thickness (m).

**Calculated result:** Effective length: 29.96 mm; extension per edge: 0.74 mm; physical length: 28.49 mm.

**Software implementation:** [utils.py — physical_patch_length()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L25-L41)

## 3.e Microstrip feed line width

The feed line width required to obtain the specified characteristic impedance is estimated with the narrow-microstrip approximation:

``` math
A = \frac{Z_{0}}{60}\sqrt{\frac{\varepsilon_{r} + 1}{2}} + \frac{\varepsilon_{r} - 1}{\varepsilon_{r} + 1}\left( 0.23 + \frac{0.11}{\varepsilon_{r}} \right)
```

``` math
W_{\mathrm{feed}} = h\frac{8e^{A}}{e^{2A} - 2}
```

Where:

- $`W_{\mathrm{feed}}`$: Microstrip feed line width (m).
- $`Z_{0}`$: Desired characteristic impedance of the feed line (Ω).
- $`\varepsilon_{r}`$: Relative permittivity of the substrate (dimensionless).
- $`h`$: Substrate thickness (m).
- $`A`$: Dimensionless intermediate parameter used to calculate the width.
- $`e`$: Base of the natural logarithm (dimensionless).

The coefficient 60 has units of ohms. Valid for $`W_{\mathrm{feed}}/h < 2`$. The calculated ratio is 1.880.

**Calculated result:** 3.01 mm.

**Software implementation:** [utils.py — microstrip_feed_width()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L43-L52)

## 3.f Patch edge input resistance

The resonant input resistance at the radiating edge is estimated from the individual and mutual radiation conductances of the two equivalent radiating slots. The helper functions `integrand()` and `mutual_integrand``()` evaluate the expressions $`F`$ and $`F_{12}`$, respectively, for numerical integration.

``` math
k_{0} = \frac{2\pi}{\lambda_{0}},\quad a = \frac{k_{0}W}{2}
```

``` math
F(\theta) = \left( \frac{\sin\left( a\cos\theta \right)}{\cos\theta} \right)^{2}\sin^{3}\theta
```

``` math
F_{12}(\theta) = F(\theta)J_{0}\left( k_{0}L\sin\theta \right)
```

``` math
G_{1} = \frac{1}{120\pi^{2}}\int_{0}^{\pi}F(\theta)\, d\theta,\quad G_{12} = \frac{1}{120\pi^{2}}\int_{0}^{\pi}F_{12}(\theta)\, d\theta
```

``` math
R_{\mathrm{edge}} = \frac{1}{2\left( G_{1} + G_{12} \right)}
```

Where:

- $`R_{\mathrm{edge}}`$: Resonant input resistance at the radiating edge (Ω).
- $`G_{1}`$: Radiation conductance of an individual radiating slot (S).
- $`G_{12}`$: Mutual radiation conductance between the two radiating slots (S).
- $`k_{0}`$: Free-space wavenumber (rad/m); $`\lambda_{0}`$: Free-space wavelength (m), obtained from $`f_{0}`$, the target operating frequency (Hz).
- $`W`$: Initial patch width (m); $`L`$: Physical patch length (m).
- $`\theta`$: Angular integration variable (rad).
- $`a`$: Dimensionless intermediate parameter.
- $`F(\theta)`$: Individual-slot integrand (dimensionless); $`F_{12}(\theta)`$: Mutual-slot integrand (dimensionless).
- $`J_{0}`$: Bessel function of the first kind, order zero (dimensionless);

At $`\theta = \pi/2`$, the sine-to-cosine quotient has a removable singularity; the code substitutes its limiting value $`a`$. The conductance normalization uses the coefficient 120 Ω.

**Calculated result:** $`G_{1}`$ = 0.9527 mS; $`G_{12}`$ = 0.5836 mS; $`R_{\mathrm{edge}}`$ = 325.47 Ω.

**Software implementation:** [utils.py — patch_edge_resistance()](https://github.com/mateus1959/Electrical-Engineering/blob/afad13471232761731c3ef0d8a6e873daa10ae9b/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L118-L184)

## 3.g Inset Feed Geometry 

The inset feed depth required to match the patch input resistance to the feed line impedance is estimated using the cosine-squared resistance model:

``` math
y_{0} = \frac{L}{\pi}\cos^{- 1}\sqrt{\frac{Z_{0}}{R_{\mathrm{edge}}}}
```

Where:

- $`y_{0}`$: Inset feed depth measured inward from the radiating edge (m).
- $`L`$: Physical patch length (m).
- $`Z_{0}`$: Desired characteristic impedance of the feed line (Ω).
- $`R_{\mathrm{edge}}`$: Resonant input resistance at the radiating edge (Ω).

The function requires $`0 < Z_{0} \leq R_{\mathrm{edge}}`$ and uses the principal inverse cosine.

**Calculated result:** 10.59 mm.

**Software implementation:** [utils.py — inset_feed_depth()](https://github.com/mateus1959/Electrical-Engineering/blob/0921f7f8820ff9d4c5ae0fb34f2ccfd89858adfa/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L86-L93)

The inset gap width I start with is arbitrarily set to 0.5 mm:

``` math
g = 0.5\ mm
```

The total inset notch width is therefore:

``` math
W_{notch} = W_{f} + 2g
```

Where

- $`W_{notch}`$: Inset notch width (m).

- $`W_{f}`$: Microstrip feed line width (m)

**Calculated result:** **4.01 mm**

**Software implementation: [utils.py — total_notch_width()](https://github.com/mateus1959/Electrical-Engineering/blob/54a3bf25dcc394698757c0ae2557e4a0a2a6c163/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py?utm_source=chatgpt.com#L209-L226)**

## 3.h Microstrip feed line length 

The total microstrip feed line length will be the inset depth added to the external feed line length. The external feed line length is the length of the microstrip feed line extending beyond the patch, quantity which I arbitrarily set to 10 mm initially. This initial value may be revised following electromagnetic simulation.

``` math
L_{feed} = y_{0} + L_{external}
```

Where:

- $`y_{0}`$: inset depth (m).

- $`L_{external}`$: Feed line length extending from the radiating edge of the patch to the PCB edge (m).

**Calculated result: 20.59 mm**

**Software implementation: [utils.py - total_feed_length()](https://github.com/mateus1959/Electrical-Engineering/blob/9b2db98c11de7c6e0739e51b57b25abc36704db5/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L228-L245)**

## 3.i Ground plane

For the ground plane dimensions I use an initial margin of three substrate thicknesses around the non-feed edges:

``` math
m = 3*h
```

``` math
W_{gnd} = W + 2m
```

``` math
L_{g} = L + L_{external} + m
```

Where:

- $`m`$: Ground plane margin dimensions around the non-feed edges.

- $`W_{gnd}`$: Ground plane width.

- $`W`$: Initial patch width (m).

- $`L_{g}`$: Ground plane length (m).

- $`L`$: Initial patch length (m).

- $`L_{external}`$: Feed line length extending from the radiating edge of the patch to the PCB edge (m).

**Calculated results:**

- $`\mathbf{m = \ }`$**4.80 mm**

- $`\mathbf{W}_{\mathbf{gnd}}\mathbf{= \ }`$**46.49 mm**

- $`\mathbf{L}_{\mathbf{g}}\mathbf{=}`$ **43.29 mm**

**Software implementation: [utils.py – ground_plane_dimensions()](https://github.com/mateus1959/Electrical-Engineering/blob/3cef6153932bb99d204c1d716960c980d8f92211/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L247-L289)**

# 4. Baseline Antenna Layout

Using Keysight ADS I create a layout named “Inset_Fed_Patch_Baseline” because my antenna is inset fed and of type patch. Baseline means this is a layout based on the analytical results, different from the optimized layout. The optimized layout is obtained after the EM simulation.

## 4.a Substrate Stackup and Material Configuration

The technology for library I choose is “Create PCB Technology”.

I choose the following settings:

<img src="images/media/image1.png" style="width:6.49405in;height:2.32042in" /><img src="images/media/image2.png" style="width:5.27449in;height:2.82738in" />

<img src="images/media/image3.png" style="width:4.56904in;height:3.77401in" />

<img src="images/media/image4.png" style="width:3.24267in;height:2.80377in" />

## 4.b Polygon Coordinate Generation

I draw a [rough sketch](https://github.com/mateus1959/Electrical-Engineering/blob/588eda09cb60eaa3bc2ce8537813f03d567fa7fb/2.45GHz-Microstrip-Patch-Antenna/Documentation/Hand-Drawings.pdf) on paper to calculate polygon coordinate entries (coordinates in milimeters). I also implement [code](https://github.com/mateus1959/Electrical-Engineering/blob/94381f032660c820d5404c1d24c1aa9b4436e8ba/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L293-L347) to calculate polygon coordinate entries so I do not have to draw sketches manually again. The code generates the polygon vertices based on the analytical antenna dimensions. The output in exported automatically to a [text file](https://github.com/mateus1959/Electrical-Engineering/blob/0643dbf96b7dbb34fc0abfd3931e3fa0ef01a8db/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/outputs/patch_coordinates.txt).

## 4.c Copper Conductor Geometry

I lay out the [top copper geometry](https://github.com/mateus1959/Electrical-Engineering/blob/601b2a065b19a6b7cf039b8eb06e90e8d5adf6e2/2.45GHz-Microstrip-Patch-Antenna/Documentation/images/layout/top-copper-geometry.png) using the polygon feature and the vertices text file.

I lay out the ground plane. I get the coordinates using this [ground plane vertices function](https://github.com/mateus1959/Electrical-Engineering/blob/3b71b9b05e736f7c7464d69663c31dd5ec8b6f0a/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L349-L364). The function’s output is exported automatically to this [ground-coordinates.txt](https://github.com/mateus1959/Electrical-Engineering/blob/3b71b9b05e736f7c7464d69663c31dd5ec8b6f0a/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/outputs/ground_coordinates.txt).

The thickness of the conductor layers is 0.035 mm.

## 4.e FR4 Core Substrate Configuration

The material properties of the dielectric substrate:

- Relateive permittivity: 4.5

- Thickness: 1.6 mm

- Relative permeability: 1

- Loss tangent: 0.02

The dielectric loss tangent is set to 0.02 as an engineering approximation for conventional FR4. This value is subject to revision upon confirmation of the actual laminate specifications.

## 4.f Excitation Port Configuration

I define a single excitation port at the external end of the microstrip feed line, with its positive terminal connected to the top copper conductor and its negative terminal connected to the bottom ground plane. The port reference impedance is set to 50 Ω.

# 5. Electromagnetic Simulation

## 5.a Initial Baseline Simulation

I perform the initial electromagnetic simulation using Keysight ADS Momentium Microwave to evaluate the **frequency response** of the analytically designed antenna. I configure an adaptive frequency sweep from 2 GHz to 3 GHz with a maximum of 50 simulation points. The lowest sampled S<sub>11</sub> magnitude is -7.389 dB at 2.50 GHz. However, only seven discrete frequency points are evaluated. A finer frequency sweep is therefore required to accurately characterize the response near the target operating frequency of 2.45 GHz before proceeding with geometry optimization. Find all the records [here](https://github.com/mateus1959/Electrical-Engineering/tree/74859dc49bfab099f7a082746bce9a4ee0298c70/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-01).

<img src="images/media/image5.png" style="width:5.0682in;height:2.96724in" />

I write a [script](https://github.com/mateus1959/Electrical-Engineering/blob/cf697941019535afc85aa3cb68e36918cb142582/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/simulation_analysis.py#L8-L35) was developed using the scikit-rf library to automate the processing of Touchstone (.s1p) files exported from Keysight ADS. The script accepts a file path as a command-line argument, extracts the frequency-dependent S₁₁ data and reference impedance, identifies the minimum sampled S₁₁ and its corresponding frequency, and calculates the percentage of incident power reflected at that frequency. Error handling was implemented for missing files. This approach enables consistent analysis across multiple simulation runs and establishes a foundation for future automated RF measurement analysis.

## 5.b Refined Frequency Sweep

For the second simulation, I configure a linear frequency sweep from 2.2 GHz to 2.7 GHz with a frequency step of 5 MHz, resulting in 101 discrete simulation points. The minimum sampled S₁₁ is −10.713 dB at 2.475 GHz. At the target operating frequency of 2.45 GHz, S₁₁ is −8.248 dB, indicating that the baseline antenna does not yet satisfy the −10 dB design requirement. All simulation results are available [here](https://github.com/mateus1959/Electrical-Engineering/tree/401f43f92c8bcdeb9fc886668ce1025b3c85b5e3/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-02).

Before optimizing antenna geometry I plot the real and imaginary components of the antenna’s input impedance in ADS:

<img src="images/media/image6.png" style="width:7.5in;height:3.25in" />

The resonance frequency is that where the input reactance is equal to zero. I was not satisfied with this plot because the input reactance is never equal to zero. So I investigated the EM setup and found a few possible issues:

1.  The port’s feed type was set to auto

2.  The reference offset was set to N/A

For strip conductors such as my microstrip feed line, ADS Momentum typically resolves **Auto** to **Direct** excitation rather than TML calibration. I want TML calibration because TML calibration is specifically intended to model excitation through a transmission line and remove certain unwanted port discontinuity effects. So I change those by setting:

1.  Port feed type to TML

2.  Reference offset to 0

I do not modify any other parameters. My idea is to isolate the effect of TML calibration and determine whether the previously observed capacitive reactance was influenced by the excitation method. I run simulation 3, repeating the 2.2–2.7 GHz frequency sweep with 101 points, all results are available [here](https://github.com/mateus1959/Electrical-Engineering/tree/61fb469c08e326cea04cc8bd4fcbb0f548d74ebb/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-03).

But when running simulation 3 I identify through a warning a significant problem with my simulation port configuration. My antenna operates at 2.45 GHz, but Momentum warns that my negative pin becomes electrically large above 0.35865 GHz. [Keysight Technologies warns](https://github.com/mateus1959/Electrical-Engineering/blob/939f6a5abb9357f232f4d57400354d912d42a027/2.45GHz-Microstrip-Patch-Antenna/Documentation/Keysight_Application_note.pdf) that “if a layout pin is placed on the edge of a metal polygon, then by default, the entire edge will be used to excite the structure. Therefore, the edge should be smaller than 10% of the wavelength at the highest simulation frequency. Because of this, special care is needed when placing edge pins on large pieces of metal, such as finite ground planes.” To fix this problem I define a custom, narrower edge pin for P2 instead of allowing Momentum to use the entire ground plane edge. I draw a polyline along the ground plane edge over the microstrip feed line width only.

Additionally, since my antenna uses a finite ground plane with explicit positive and negative terminals, Direct is the more appropriate starting configuration under Keysight's documented guidelines.

After the corrections, I run simulation 4, repeating the 2.2–2.7 GHz frequency sweep with 101 points. The idea is to isolate the effect of correcting the negative pin's size before investigating anything else. The electrically large pin warning has disappeared, which is a good indication that my correction worked. The corrected port configuration produces a modest improvement, all results are available [here](https://github.com/mateus1959/Electrical-Engineering/tree/4f5197ad3216736093e05c3879b625c66753d9ea/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-04). S<sub>11</sub> at the target operating frequency of 2.45 GHz decreases by 0.386 dB, and is now -8.634 dB. But it still falls short of the desired -10 dB design requirement.

<img src="images/media/image7.png" style="width:7.5in;height:1.49236in" />

Based on these results, we confirm that the oversized ground pin was not the sole cause of the capacitive input impedance. The input reactance remains negative across all 101 sampled frequencies in Run-04. Its closest approach to zero is −27.14 Ω at 2.490 GHz.

## 5.c Antenna Geometry Optimization

### Patch Length Sweep

Following the corrected excitation port configuration in Run-04, the minimum sampled S₁₁ occurs at 2.475 GHz, while the input impedance at the target operating frequency of 2.45 GHz is 47.51 − j38.75 Ω.

Since the patch length primarily controls the fundamental resonant frequency, I investigate its influence on the antenna's impedance response through a controlled parametric sweep. The hypothesis is that increasing the patch length may shift the impedance response toward lower frequencies.

I vary the physical patch length by ±0.300 mm relative to its analytical baseline of 28.4911 mm, while keeping the patch width, inset depth, feed geometry, ground plane dimensions, substrate properties, and excitation port configuration unchanged.

The results will be compared in terms of input impedance, S₁₁, and impedance bandwidth to determine how patch length affects antenna performance.

I use the following formula to implement [input impedance calculation](https://github.com/mateus1959/Electrical-Engineering/blob/084f86af4f5962046a63ab0b2dddbe81843dca6b/2.45GHz-Microstrip-Patch-Antenna/Antenna-Calculator/python/utils.py#L466-L483) into my utils library using the following formula:

``` math
Z_{in} = 50\frac{1 + S_{11}}{1 - S_{11}}
```

Results are in the following table:

| **Paremeter** | **Baseline (Run-04)** | **Run-05 Plus 0p3** | **Run-06 Minus 0p3** |
|----|:--:|:--:|:--:|
| Patch length (mm) | 28.4911 | 28.7911 | 28.1911 |
| Frequency of Min. S11 | 2.4750 GHz | 2.4500 GHz | 2.5000 GHz |
| Minimum S11 | -11.123 dB | -11.747 dB | -10.500 dB |
| Reflected Power (2.45 GHz) | 13.70% | 6.69% | 27.76% |
| S11 (2.45 GHz) | -8.634 dB | -11.747 dB | -5.566 dB |
| VSWR (2.45 GHz) | 2.18 | 1.70 | 3.23 |
| -10 dB bandwidth | 30.489 MHz | 37.021 MHz | 20.981 MHz |
| Input Resistence | 47.51 Ω | 64.77 Ω | 35.75 Ω |
| Input Reactance | −38.75 Ω | −26.65 Ω | −50.44 Ω |

Simulation records: [Run-05](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-05), [Run-06](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-06).

Run-05 is selected as the new baseline for subsequent geometry optimization because it achieves the minimum sampled S₁₁ of −11.747 dB at the target operating frequency of 2.45 GHz, satisfying the −10 dB design requirement. However, its input impedance of 64.77 − j26.65 Ω indicates that further impedance matching is possible. I therefore retain the patch length of 28.7911 mm and proceed with a controlled inset-depth sweep of ±0.5 mm to investigate its influence on input impedance, S₁₁, and impedance bandwidth while keeping all other independent design parameters unchanged.

### Inset Depth Sweep

Based on the patch length sweep results, I select Run-05 as the new optimization baseline, retaining a physical patch length of 28.7911 mm. This geometry satisfies the −10 dB design requirement and produces the minimum sampled S₁₁ at the target operating frequency of 2.45 GHz.

To further improve impedance matching, I investigate the influence of the inset feed depth by varying it by ±0.500 mm relative to its baseline value of 10.593 mm. All other geometry and simulation parameters remain unchanged.

In Run-07, increasing the inset depth results in poorer impedance matching, with S₁₁ increasing to −9.205 dB at 2.45 GHz. The deterioration is primarily associated with an increase in the magnitude of the capacitive input reactance.

Run-08 was intended to evaluate a decrease in inset depth. However, a numerical comparison of the Touchstone files reveals a maximum difference in S₁₁ magnitude of only 0.0038 dB across all 101 frequency points relative to Run-05. Upon inspecting the layout polygon vertices in ADS, I discover that the inset depth was unintentionally left unchanged.

I retain Run-08 for traceability but exclude it as an independent geometry variation. I correct the polygon vertices to obtain an inset depth of 10.093 mm and repeat the simulation as Run-09.

| **Parameter** | **Run-05 (Baseline)** | **Run-07** | **Run-08 (Invalid Variation)** | **Run-09** |
|----|:--:|:--:|:--:|:--:|
| Inset depth (mm) | 10.593 | 11.093 | 10.593 | 10.093 |
| Frequency of minimum S₁₁ (GHz) | 2.450 | 2.450 | 2.450 | 2.4550 |
| Minimum S₁₁ (dB) | −11.747 | −9.205 | −11.751 | -13.739 |
| S₁₁ at 2.45 GHz (dB) | −11.747 | −9.205 | −11.751 | -13.364 |
| Input resistance at 2.45 GHz (Ω) | 64.77 | 66.52 | 64.83 | 60.60 |
| Input reactance at 2.45 GHz (Ω) | −26.65 | −39.28 | −26.62 | -21.75 |
| Reflected power at 2.45 GHz (%) | 6.69 | 12.01 | 6.68 | 4.61% |
| VSWR at 2.45 GHz | 1.70 | 2.06 | 1.70 | 1.55 |
| −10 dB bandwidth (MHz) | 37.021 | N/A | 37.021 | 50.886 |

Simulation records: [Run-07](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-07), [Run-08](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-08), [Run-09](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-09).

The corrected Run-09 demonstrates that decreasing the inset depth by 0.500 mm improves impedance matching at the target operating frequency. Relative to Run-05, S₁₁ at 2.45 GHz decreases from −11.747 dB to −13.364 dB, while the −10 dB impedance bandwidth increases from 37.021 MHz to 50.886 MHz. Both the input resistance and reactance move closer to the desired impedance of 50 + j0 Ω. Although the frequency of minimum S₁₁ shifts to 2.455 GHz, the antenna exhibits improved matching at the target operating frequency. I therefore select Run-09 as the new optimization baseline for subsequent geometry investigations.

Given the improvements observed in Run-09, I investigate whether a further reduction in inset depth can improve impedance matching at the target operating frequency. For Run-10, I decrease the inset depth by an additional 0.500 mm, from 10.093 mm to 9.593 mm, while keeping all other independent geometry and simulation parameters unchanged. This modification brings the input impedance closer to 50 + j0 Ω, further reduces S₁₁ at 2.45 GHz, and improves the −10 dB impedance bandwidth. Previous results suggest that decreasing the inset depth improves impedance matching, this trend has now been experimentally verified through further electromagnetic simulation.

| **Parameter** | **Run-05 (Baseline)** | **Run-09** | **Run-10** |
|----|:--:|:--:|:--:|
| Inset depth (mm) | 10.593 | 10.093 | 9.593 |
| Frequency of minimum S₁₁ (GHz) | 2.450 | 2.4550 | 2.4550 |
| Minimum S₁₁ (dB) | −11.747 | -13.739 | -16.273 |
| S₁₁ at 2.45 GHz (dB) | −11.747 | -13.364 | -15.530 |
| Input resistance at 2.45 GHz (Ω) | 64.77 | 60.60 | 58.25 |
| Input reactance at 2.45 GHz (Ω) | −26.65 | -21.75 | -16.35 |
| Reflected power at 2.45 GHz (%) | 6.69 | 4.61% | 2.80% |
| VSWR at 2.45 GHz | 1.70 | 1.55 | 1.40 |
| −10 dB bandwidth (MHz) | 37.021 | 50.886 | 61.470 |

Simulation record: [Run-10](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-10)

To further investigate the relationship between inset depth and impedance matching, I perform Run-11 by decreasing the inset depth from 9.593 mm to 9.093 mm while keeping all other independent geometry and simulation parameters unchanged. At the target operating frequency of 2.45 GHz, S₁₁ decreases from −15.530 dB to −17.596 dB, corresponding to a 37.9% reduction in reflected power relative to Run-10. The input impedance approaches the desired value of 50 + j0 Ω, while the −10 dB impedance bandwidth increases from 61.470 MHz to 69.866 MHz. Although the frequency of minimum S₁₁ shifts to 2.460 GHz, impedance matching at the target operating frequency continues to improve. I therefore select Run-11 as the new optimization baseline for further investigation.

| **Parameter** | **Run-10** | **Run-11** |
|----|:--:|:--:|
| Inset depth (mm) | 9.593 | 9.093 |
| Frequency of minimum S₁₁ (GHz) | 2.4550 | 2.4600 |
| Minimum S₁₁ (dB) | -16.273 | -20.198 |
| S₁₁ at 2.45 GHz (dB) | -15.530 | -17.596 |
| Input resistance at 2.45 GHz (Ω) | 58.25 | 53.92 |
| Input reactance at 2.45 GHz (Ω) | -16.35 | -13.25 |
| Reflected power at 2.45 GHz (%) | 2.80% | 1.74% |
| VSWR at 2.45 GHz | 1.40 | 1.30 |
| −10 dB bandwidth (MHz) | 61.470 | 69.866 |
| Simulation record: [Run-11](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-11). |  |  |

Once again, to further investigate the relationship between inset depth and impedance matching, I perform Run-11 by decreasing the inset depth from 9.093 mm to 8.593 mm while keeping all other independent geometry and simulation parameters unchanged. At the target operating frequency of 2.45 GHz, S₁₁ decreases from −17.596 dB to −19.956 dB, corresponding to a 13.41% reduction in reflected power relative to Run-10. The input impedance approaches the desired value of 50 + j0 Ω, while the −10 dB impedance bandwidth increases from 69.866 MHz to 75.649 MHz. The frequency of minimum S₁₁ does not shift again. I therefore select Run-12 as the new optimization baseline for further investigation.

| **Parameter** | **Run-11** | **Run-12** |
|----|:--:|:--:|
| Inset depth (mm) | 9.093 | 8.593 |
| Frequency of minimum S₁₁ (GHz) | 2.4600 | 2.4600 |
| Minimum S₁₁ (dB) | -20.198 | -25.422 |
| S₁₁ at 2.45 GHz (dB) | -17.596 | -19.956 |
| Input resistance at 2.45 GHz (Ω) | 53.92 | 51.24 |
| Input reactance at 2.45 GHz (Ω) | -13.25 | -10.15 |
| Reflected power at 2.45 GHz (%) | 1.74% | 1.01% |
| VSWR at 2.45 GHz | 1.30 | 1.22 |
| −10 dB bandwidth (MHz) | 69.866 | 75.649 |
| Simulation record: [Run-12](https://github.com/mateus1959/Electrical-Engineering/tree/main/2.45GHz-Microstrip-Patch-Antenna/Simulations/ADS/Results/Run-12). |  |  |

## 5.d Final Simulation Results

# 6. Fabrication

- PCB layout

- Manufacturing specifications

# 7. Experimental Validation

- Measurement equipment and configuration

- Measured antenna performance

# 8. Results and Discussion

- Analytical, simulated and measured results comparison

- Sources of discrepancies

- Design limitations

# 9. Conclusion
