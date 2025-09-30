opcion = input('''
               Ingrese la opcion  a la que quiere acceder (1/2/3): 
                1-) Registro de nuevos usuarios 
                2-) Registro de nuevos libros
                3-) prestamo de libros  
               ''')

if opcion==1:
    
    nombre_nuevo_u= input("Ingrese el nombre del nuevo usuario que se quiere registrar: ")
    cc= input("Ingrese la cedula del nuevo usuario que se quiere registrar: ")

elif opcion==2:
    nombre_nuevo_l= input("Ingrese el nombre del nuevo libro que quiere registrar: ")
    codigo_ln= input("Ingrese el codigo del nuevo libro que quiere registrar: ")
    
elif opcion==3:
    nombre_libro_e= input("Ingrese el nombre del libro que se va a prestar: ")
    codigo_libro_e= input("Ingrese el codigo del libro que se va a prestar: ")
    estado_libro= input("ingrese el estado del libro del 1 al 10: ")
    tiempo_prestamo= input("Ingrese el tiempo que se va a prestar el libro en dias (no se puede prestar mas de 30 dias):")



class biblioteca_unversitaria:     #se crea la clase que va a contener los atributos y los metodos de una biblioteca universitaria

    def __init__(self,nombre_nuevo_u,cc,nombre_nuevo_l,codigo_l, nombre_libro_e, codigo_libro_e, estado_libro):   #metodo constructor para los atributos de la clase     
        
        self.nombre_nuevo_u= nombre_nuevo_u  
        self.cc=cc
        self.nombre_nuevo_l= nombre_nuevo_l
        self.codigo_l= codigo_l
        self.nombre_libro_e= nombre_libro_e
        self. codigo_libro_e= codigo_libro_e
        self.estado_libro= estado_libro

    def registrar_nuevo_u(): 
        print(f"¡El usuario {nombre_nuevo_u} con cedula {cc} ha sido registrado exitosamente en el sistema!")

    def registrar_nuevo_l():
        print(f"¡El libro {nombre_nuevo_l} con codigo {codigo_ln} ha sido registrado exitosamente en el sistema!")
        
    def prestar_libro():
        if estado_libro<8:
            print("El libro no se encuentra en condiciones adecuadas para su prestamo. Reportelo a administracion.")
        elif tiempo_prestamo<7 or tiempo_prestamo>30:
            print("El tiempo de prestamo es invalido. Recuerde que no se puede prestar menos de una semana ni tampoco mas de un mes.")
        else:
            print(f"El libro {nombre_libro_e} con codigo {codigo_libro_e} ya se puede entregar. Recuerdele al usuario que el libro esta en buenas condiciones para su devolucion.")