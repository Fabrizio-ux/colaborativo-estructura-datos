console.log("========== ARREGLOS ==========");

// Crear arreglo con valores aleatorios
let arreglo = Array.from({ length: 10 }, () => Math.floor(Math.random() * 100));

console.log("\nArreglo original:");
console.log(arreglo);

// Recorrido clásico
console.log("\nRecorrido con for clásico:");
for (let i = 0; i < arreglo.length; i++) {
    console.log(`Posición ${i}: ${arreglo[i]}`);
}

// Recorrido for-each
console.log("\nRecorrido con for-each:");
arreglo.forEach(valor => console.log(valor));

// Cambiar impares por 0
let arregloImpares = arreglo.map(num => num % 2 !== 0 ? 0 : num);
console.log("\nImpares a 0:");
console.log(arregloImpares);

// Multiplicar por índice
let arregloIndice = arreglo.map((num, i) => num * i);
console.log("\nMultiplicado por índice:");
console.log(arregloIndice);

// Búsqueda lineal
let valorBuscado = arreglo[3];
let posicion = arreglo.indexOf(valorBuscado);

console.log(`\nBúsqueda del valor ${valorBuscado}:`);
console.log(`Posición: ${posicion}`);


// MATRICES
console.log("\n========== MATRICES ==========");

let matriz = [
    [1,2,3],
    [4,5,6],
    [7,8,9]
];

console.log("\nMatriz original:");
console.table(matriz);

// Recorrido por columnas
console.log("\nRecorrido por columnas:");
for (let col = 0; col < 3; col++) {
    let fila = "";
    for (let row = 0; row < 3; row++) {
        fila += matriz[row][col] + " ";
    }
    console.log(fila);
}

// Suma total
let suma = matriz.flat().reduce((acc, val) => acc + val, 0);
console.log("\nSuma total:", suma);

// Intercambiar filas
[matriz[0], matriz[2]] = [matriz[2], matriz[0]];

console.log("\nMatriz intercambiada:");
console.table(matriz);


// COMPARATIVA
console.log("\n========== COMPARATIVA ==========");
console.log("JavaScript permite arreglos dinámicos y flexibles.");
console.log("No requiere tipado estricto.");