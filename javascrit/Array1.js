//ARRAY: PRPIEDADES, ACCESO & PROGRAMACION


//1. SINTAXIS Array()

const ListaDeProfesores = Array("Nestor","Eliana", "Richard","Vanesa","santi")
console.log (ListaDeProfesores)




const listaNumeros = Array(2);
console.log(listaNumeros)


console.log ("-----------");

//2.sintaxis literal = []

const numeroUnicoLiteral = [2]

console.log("---------------------")
//------------------//
//array: mutabilidad//
//------------------//


ListaDeProfesores.push ("johan")
console.log (ListaDeProfesores)//mutabilidad


//inmutabilidad

const nuevos = ListaDeProfesores.concat("maturana");
console.log (nuevos);

//verificacion de array
const listaJuegos = []
