const ListaFrutas = ["manzana" , "pera" , "fresa"]
const verificador = Array.isArray(ListaFrutas)

console.log ("es unn array?:" , verificador)




//ARRAY DE SUMA 
const ListaNumero = Array(1 , 2 , 3 , 4 , 5)
console.log(ListaNumero.length)
let suma = 0


for (i = 0; i < ListaNumero.length;i++ ){

    suma += ListaNumero[i]
   
}

 console.log ("El resultado es: ", suma)


 console.log("------------------------------------")

//PUSH -

const listaDePaises = ['hi fiurer','Rapi','Sin mar']
const nuevosPaises = listaDePaises.push('ibai')
console.log (listaDePaises)
console.log (nuevosPaises)

//POP

//const eliminarPais = listaDePaises.pop()
//console.log (eliminarPais)
//console.log (listaDePaises)

const emptyArray = []
console.log (emptyArray.pop())