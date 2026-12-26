const c = 299792458;           // Speed of light (m/s)

// Returns the effective relative permittivity for microstrip line calculations
function effectiveRelativePermittivity(epsilon_r, s){
    let x = 0.56 
          * Math.pow(((epsilon_r - 0.9) 
          / (epsilon_r +3)), 0.05);
    let y = 1 
          + 0.02
          * Math.log(
            (Math.pow(s,4) 
            + 3.7 
            * Math.pow(10,-4)
            * Math.pow(s,2) 
            ) / (
            Math.pow(s,4) 
            + 0.43
            )
          );
    let epsilon_eff = (epsilon_r + 1) / 2
                        + ((epsilon_r - 1) / 2)
                        * Math.pow((1 + 10 / s), -x*y);
    return epsilon_eff;
}

// Returns the characteristic impedance of the microstrip transmission line
function microstripCharacteristicImpedance(w, h, epsilon_r) {
    const s = microstripWidthToThicknessRatio(w, h);
    const t = Math.pow(30.67 / s, 0.75);
    const epsilon_eff = effectiveRelativePermittivity(epsilon_r, s);

    const numerator = 6 + (2 * Math.PI - 6) * Math.exp(-t);
    const logArgument = numerator / s + Math.sqrt(1 + 4 / s**2);

    const Z0 = 60 / Math.sqrt(epsilon_eff) * Math.log(logArgument);
    return Z0;
}

// Returns the width-to-thickness ratio for the microstrip line
function microstripWidthToThicknessRatio(w, h){
    return w/h;
}

function calculateMicrostrip(w, h, epsilon_r) {
    const s = microstripWidthToThicknessRatio(w, h);
    const epsilon_eff = effectiveRelativePermittivity(epsilon_r, s);
    const Z0 = microstripCharacteristicImpedance(w, h, epsilon_r);
    const R = 0;
    const G = 0;
    const C = Math.sqrt(epsilon_eff) / (Z0*c);
    const L = Math.pow(Z0,2) * C;
    const vp = c / Math.sqrt(epsilon_eff);
    console.table({w, h, epsilon_r, s, epsilon_eff, Z0, R, G, C, L, vp});
    return { R, L, C, G, Z0, vp, epsilon_eff };
}

export { effectiveRelativePermittivity, microstripCharacteristicImpedance,
         microstripWidthToThicknessRatio, calculateMicrostrip
 };