// ===============================
// Sistema de Información Ambiental
// funciones.js
// ===============================


// Confirmar eliminación
function confirmarEliminar() {

    return confirm("¿Está seguro de eliminar este registro?");

}


// ===============================
// Validar formularios
// ===============================

function validarFormulario(formulario) {

    let campos = formulario.querySelectorAll("input[required], textarea[required], select[required]");

    for (let i = 0; i < campos.length; i++) {

        if (campos[i].value.trim() == "") {

            alert("Todos los campos son obligatorios.");

            campos[i].focus();

            return false;

        }

    }

    return true;

}



// ===============================
// Vista previa de imágenes
// ===============================

function vistaPrevia(input) {

    if (input.files && input.files[0]) {

        let lector = new FileReader();

        lector.onload = function(e){

            let imagen = document.getElementById("preview");

            if(imagen){

                imagen.src = e.target.result;

                imagen.style.display = "block";

            }

        }

        lector.readAsDataURL(input.files[0]);

    }

}



// ===============================
// Buscador de tablas
// ===============================

function buscarTabla() {

    let input = document.getElementById("buscar");

    if(!input) return;

    let filtro = input.value.toUpperCase();

    let tabla = document.getElementById("tabla");

    let filas = tabla.getElementsByTagName("tr");

    for(let i=1;i<filas.length;i++){

        let mostrar=false;

        let columnas=filas[i].getElementsByTagName("td");

        for(let j=0;j<columnas.length;j++){

            let texto=columnas[j].textContent || columnas[j].innerText;

            if(texto.toUpperCase().indexOf(filtro)>-1){

                mostrar=true;

            }

        }

        filas[i].style.display=mostrar?"":"none";

    }

}



// ===============================
// Fecha automática
// ===============================

window.onload=function(){

    let fecha=document.getElementById("fecha");

    if(fecha){

        let hoy=new Date();

        let dia=String(hoy.getDate()).padStart(2,"0");
        let mes=String(hoy.getMonth()+1).padStart(2,"0");
        let anio=hoy.getFullYear();

        fecha.value=anio+"-"+mes+"-"+dia;

    }

}



// ===============================
// Animación de tarjetas
// ===============================

document.addEventListener("DOMContentLoaded",function(){

    let tarjetas=document.querySelectorAll(".card");

    tarjetas.forEach(function(card,index){

        card.style.opacity="0";
        card.style.transform="translateY(20px)";

        setTimeout(function(){

            card.style.transition="0.5s";

            card.style.opacity="1";
            card.style.transform="translateY(0px)";

        },index*120);

    });

});



// ===============================
// Mensaje de bienvenida
// ===============================

function bienvenida(){

    console.log("Sistema de Información Ambiental");

}