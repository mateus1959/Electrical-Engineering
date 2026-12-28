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

export { getNumber, formatSI };