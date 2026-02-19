const readline = require ("readline")

const rl = readline.createInterface(
    {
        input: process.stdin,
        output: process.stdout

    }
)

//estructura de readline
//rl.question ("cual es tu nombre?: " ,   (nombreDeUsuario)=> {

   //codigo a ejecutar

   //console.log ("hola!" , nombreDeUsuario)
 //  rl.close

//} )




//rl.question ("cual es tu edad?: ", (edadDeUsuario)=>
    
// {conversion = parseInt(edadDeUsuario) + 1  

    
   // console.log("tu edad es ", conversion)
    //rl.close()
    



//}
//)



rl.question ("hola, cual es tu nombre:" , (nombreDeUsuario , edad)=>
{ 
 rl.question ("cual es tu edad?: " , (edad)=>
{
   conversion  = parseInt (edad) 
   console.log ("hola " , nombreDeUsuario , "tienes ", edad) 
})

}

)
