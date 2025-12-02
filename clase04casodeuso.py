'''

    DOCUMENTACION:

*Historias de usuario- es una por cada funcionalidad
        : como .... quiero...... para/con el proposito de ....
(en base a las historias de usuarios se hace el diagrama)

### roles ###
*admin x1 :
    -crud trabajadores
    -reportes

*vendedor x10 :
    -agregar productos
    -vender productos

*cajero x2:
    -realiza facturas
    -realiza boletas


______________
______________

escenario: limite del sistema
caso de uso:
actor: asociacion:(<< include>>, <<extend  >>)
        generalizacion (-------->)


<< include>> : H.U ---> obligatorio
        para realizar un crud de trabajadores primero necesito autentificar(login) mi cuenta
        esto es obligatorio ya que si no inicio sesion , no puedo realizar el crud

<<extend  >> : opcional  --> principal
        para realizar un descuento al realizar la factura, esto no es obligatorio
        puedo generar una factura con descuento o no.

generalizacion: se apunta desde quien heredara a quien sera el padre
            el administrador quiere generar una factura, para ello tiene que heredar la funcionalidad del vendedor
            apuntaremos desde vendedor hacia administrador








'''