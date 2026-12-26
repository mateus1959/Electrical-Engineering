"use strict";
import {
    calculateMicrostrip,
        effectiveRelativePermittivity, 
        microstripCharacteristicImpedance,
        microstripWidthToThicknessRatio
} from "./microstrip.js";

const u0 = 4 * Math.PI * 1e-7;  // Approximate permeability of free space (H/m)
const e0 = 8.8541878e-12;      // Permittivity of free space (F/m)
const c = 299792458;           // Speed of light (m/s)
let Z0; // characteristic impedance of the microstrip line

function getNumber(id) { // handles all user input
    const input = document.getElementById(id)
        .value.trim().toLowerCase();

    if (["inf", "infinity", "∞"].includes(input)) {
        return Infinity;
    }

    if (input === "" || Number.isNaN(Number(input))) {
        throw new Error("Invalid input: " + id);
    }

    return Number(input);
}

function updateFields() { // show only the input fiels relevant to the type of line selected

    const lineType = document.getElementById("lineType").value;

    document.querySelectorAll(".line-inputs").forEach(group => {

        const isSelected = group.id === lineType;

        group.hidden = !isSelected;
        group.disabled = !isSelected;

    });
}

function displayResults(R, L, G, C, useSI = false) {
    const parameters = [
        {
            name: "Resistance (R′)",
            description: "Combined conductor resistance per unit length",
            value: R,
            unit: "Ω/m"
        },
        {
            name: "Inductance (L′)",
            description: "Inductance per unit length",
            value: L,
            unit: "H/m"
        },
        {
            name: "Conductance (G′)",
            description: "Insulation conductance per unit length",
            value: G,
            unit: "S/m"
        },
        {
            name: "Capacitance (C′)",
            description: "Capacitance per unit length",
            value: C,
            unit: "F/m"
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
                    ${useSI
                        ? formatSI(parameter.value, parameter.unit)
                        : `${parameter.value.toExponential(4)} ${parameter.unit}`
                    }
                </div>
            </div>
        `).join("");

}

function displaySIPrefixResults(R, L, G, C) {
    displayResults(R, L, G, C, true);
}

function formatSI(value, unit) {
    if (value === 0) return `0 ${unit}`;

    const prefixes = {
        "-12": "p",
        "-9": "n",
        "-6": "µ",
        "-3": "m",
        "0": "",
        "3": "k",
        "6": "M",
        "9": "G"
    };

    const exponent = Math.floor(
        Math.log10(Math.abs(value)) / 3
    ) * 3;

    const prefix = prefixes[exponent];

    if (prefix === undefined) {
        return `${value.toExponential(4)} ${unit}`;
    }

    const scaledValue = value / Math.pow(10, exponent);

    return `${Number(scaledValue.toPrecision(5))} ${prefix}${unit}`;
}

function main(){
    console.log("Program started.");
    let uc = 0; let  sigmac = 0; let ud = 0; let sigmad = 0; let  e = 0; let Rs = 0; // user input later
    let R; let L; let G; let C; // parameters 
    let useSI = false;

    // Update the geometric user input fields to only the relevant ones to the type of line selected
    document.getElementById("lineType").addEventListener("change", updateFields); 
    
    // Calculate the parameters upon user clicking "Enter" button
    document.getElementById("calculator").addEventListener("submit", function(event) {
        event.preventDefault();

        try {
            const lineType = document.getElementById("lineType").value;
            const frequency = getNumber("frequency");
            switch (lineType) {
                case "coaxial":
                    const a = getNumber("a");
                    const b = getNumber("b");

                    // Conductor properties
                    Rs = getNumber("Rs");
                    uc = getNumber("uc");
                    sigmac = getNumber("sigmac");

                    // Dielectric properties
                    ud = getNumber("ud");
                    sigmad = getNumber("sigmad");
                    e = getNumber("e");

                    if (a <= 0 || b <= a) {
                        throw new Error("Coaxial line requires 0 < a < b.");
                    }
                    R = Rs/(2*Math.PI)*(1/a + 1/b);
                    L = ud/(2*Math.PI)*Math.log(b/a); 
                    G = 2*Math.PI*sigmad/Math.log(b/a);
                    C = 2*Math.PI*e/Math.log(b/a);               
                    break;
                case "twoWire":
                    const d = getNumber("d");
                    const D = getNumber("D");

                    // Conductor properties
                    Rs = getNumber("Rs");
                    uc = getNumber("uc");
                    sigmac = getNumber("sigmac");

                    // Dielectric properties
                    ud = getNumber("ud");
                    sigmad = getNumber("sigmad");
                    e = getNumber("e");
                    
                    R = 2*Rs/(Math.PI*d);
                    L = ud/Math.PI * Math.log((D/d) + Math.sqrt(Math.pow((D/d), 2) - 1));
                    G = Math.PI*sigmad / Math.log((D/d) + Math.sqrt(Math.pow((D/d), 2) - 1));
                    C = Math.PI*e / Math.log((D/d) + Math.sqrt(Math.pow((D/d), 2) - 1));                     
                    break;
                case "microstrip":
                    const w = getNumber("w"); // width of the elevated strip in a microstrip line
                    const h = getNumber("h"); //height of the dielectric layer in a microstrip line
                    const epsilon_r = getNumber("epsilon_r");
                    ({ R, L, G, C } = calculateMicrostrip(w, h, epsilon_r));
                    break;
                case "stripline":
                    // Stripline equations
                    break;
                default:
                    throw new Error("Unsupported transmission line.");
            }
            displayResults(R, L, G, C, useSI);
            document.getElementById("toggleNotation").disabled = false;
        } catch (error) {
            document.getElementById("status").textContent = error.message;
        }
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
    // Toggle between SI prefix formatted results and scientific notation
    const toggleButton = document.getElementById("toggleNotation");
    document.getElementById("toggleNotation").addEventListener("click", () => {
        useSI = !useSI;
        toggleButton.textContent = useSI
            ? "Scientific notation"
            : "SI prefixes";
        displayResults(R, L, G, C, useSI);
    });

    updateFields(); 
}

export {getNumber};
main();