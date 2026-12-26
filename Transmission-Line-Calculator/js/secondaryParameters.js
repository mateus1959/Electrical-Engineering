import { getNumber, formatSI } from "./utils.js";

let usePolar = false;

function calculateSecondaryParameters(R, L, G, C, f) {
    const w = 2 * Math.PI * f; // angular frequency

    // Real and imaginary components of gamma squared
    const x = R * G - w * w * L * C;
    const y = w * (R * C + L * G);

    const magnitude = Math.hypot(x, y);

    let alpha, beta;

    // Calculate gamma = alpha + j*beta
    // Avoid numerical cancellation for low-loss lines
    if (x >= 0) {
        alpha = Math.sqrt((magnitude + x) / 2);
        beta = y / (2 * alpha);
    } else {
        beta = Math.sqrt((magnitude - x) / 2);
        alpha = y / (2 * beta);
    }

    const vp = w / beta;

    // Complex characteristic impedance
    const denominator = alpha ** 2 + beta ** 2;

    const Z0real = (R * alpha + w * L * beta) / denominator;
    const Z0imag = (w * L * alpha - R * beta) / denominator;

    return { alpha, beta, vp, Z0real, Z0imag };
}

function displayResults(results, useSI = false) {

    function format(value, unit) {
        return useSI
            ? formatSI(value, unit)
            : `${value.toExponential(4)} ${unit}`;
    }

    let impedance;

    if (usePolar) {
    const magnitude = Math.hypot(
        results.Z0real,
        results.Z0imag
    );

    const angle = Math.atan2(results.Z0imag, results.Z0real) * 180 / Math.PI;

    impedance = `${format(magnitude, "Ω")} ∠ ${angle.toFixed(2)}°`;

    } else {
    impedance = results.Z0imag === 0
        ? format(results.Z0real, "Ω")
        : `${format(results.Z0real, "Ω")}
            ${results.Z0imag < 0 ? "-" : "+"}
            j${format(Math.abs(results.Z0imag), "Ω")}`;
    }

    const parameters = [
        {
            name: "Attenuation Constant (α)",
            description: "Amplitude attenuation per unit length",
            value: format(results.alpha, "Np/m")
        },
        {
            name: "Phase Constant (β)",
            description: "Phase shift per unit length",
            value: format(results.beta, "rad/m")
        },
        {
            name: "Phase Velocity (vp)",
            description: "Speed of a constant-phase point",
            value: format(results.vp, "m/s")
        },
        {
            name: "Characteristic Impedance (Z₀)",
            description: "Voltage-to-current ratio of a traveling wave",
            value: impedance
        }
    ];

    document.getElementById("output").innerHTML =
        parameters.map(parameter => `
            <div class="result-card">
                <h3>${parameter.name}</h3>
                <p class="result-description">
                    ${parameter.description}
                </p>
                <div class="result-value">
                    ${parameter.value}
                </div>
            </div>
        `).join("");
}

function main() {

    let results;
    let useSI = false;

    const toggleButton = document.getElementById("toggleNotation");
    const polarButton = document.getElementById("togglePolar");
    const status = document.getElementById("status");

    document.getElementById("calculator").addEventListener("submit", function (event) {
        event.preventDefault();

        try {
            const R = getNumber("R");
            const L = getNumber("L");
            const G = getNumber("G");
            const C = getNumber("C");
            const f = getNumber("frequency");

            if (![R, L, G, C, f].every(Number.isFinite)
                || R < 0 || G < 0
                || L <= 0 || C <= 0 || f <= 0) {
                throw new Error("Invalid transmission line parameters.");
            }

            results = calculateSecondaryParameters(R, L, G, C, f);

            displayResults(results, useSI);

            toggleButton.disabled = false;
            polarButton.disabled = false;
            status.textContent = "";

        } catch (error) {
            status.textContent = error.message;
            document.getElementById("output").innerHTML = "";
            toggleButton.disabled = true;
            polarButton.disabled = true;
            results = undefined;
        }
        });

    toggleButton.addEventListener("click", () => {
        useSI = !useSI;

        toggleButton.textContent = useSI
            ? "Scientific notation"
            : "SI prefixes";

        displayResults(results, useSI);
    });

    polarButton.addEventListener("click", () => {
        usePolar = !usePolar;

        polarButton.textContent = usePolar
            ? "Rectangular notation"
            : "Polar notation";

        displayResults(results, useSI);
    });

    // Keep the user input values after page reload
    document.querySelectorAll("input, select").forEach(element => {

        // Restore the previously saved value
        element.value = localStorage.getItem(element.id) ?? element.value;

        // Save the value whenever the user changes it
        element.addEventListener("input", () => {
            localStorage.setItem(element.id, element.value);
        });
    });
}

main();
