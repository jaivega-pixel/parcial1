class biblioteca_unversitaria:

    def __init__(self, nombre_nuevo_u=None, cc=None, nombre_nuevo_l=None, codigo_l=None,
                 nombre_libro_e=None, codigo_libro_e=None, estado_libro=None):
        self.nombre_nuevo_u = nombre_nuevo_u
        self.cc = cc
        self.nombre_nuevo_l = nombre_nuevo_l
        self.codigo_l = codigo_l
        self.nombre_libro_e = nombre_libro_e
        self.codigo_libro_e = codigo_libro_e
        self.estado_libro = estado_libro

    def registrar_nuevo_u(self):
        mensaje1 = f"¡El usuario {self.nombre_nuevo_u} con cedula {self.cc} ha sido registrado exitosamente en el sistema!"
        print(mensaje1)
        return mensaje1

    def registrar_nuevo_l(self):
        print(f"¡El libro {self.nombre_nuevo_l} con codigo {self.codigo_l} ha sido registrado exitosamente en el sistema!")

    def prestar_libro(self, estado_libro, tiempo_prestamo):
        if estado_libro < 8:
            print("El libro no se encuentra en condiciones adecuadas para su prestamo. Reportelo a administracion.")
        elif tiempo_prestamo < 7 or tiempo_prestamo > 30:
            print("El tiempo de prestamo es invalido. Recuerde que no se puede prestar menos de una semana ni tampoco mas de un mes.")
        else:
            print(f"El libro {self.nombre_libro_e} con codigo {self.codigo_libro_e} ya se puede entregar. Recuerdele al usuario que el libro esta en buenas condiciones para su devolucion.")


while True:
    opcion = input('''\
Ingrese la opcion a la que quiere acceder (1/2/3): 
1-) Registro de nuevos usuarios 
2-) Registro de nuevos libros
3-) prestamo de libros  
''')

    if opcion == '1':
        print(".")
        nombre_nuevo_u = input("Ingrese el nombre del nuevo usuario que se quiere registrar: ")
        cc = input("Ingrese la cedula del nuevo usuario que se quiere registrar: ")
        biblioteca = biblioteca_unversitaria(nombre_nuevo_u=nombre_nuevo_u, cc=cc)
        biblioteca.registrar_nuevo_u()

    elif opcion == '2':
        nombre_nuevo_l = input("Ingrese el nombre del nuevo libro que quiere registrar: ")
        codigo_ln = input("Ingrese el codigo del nuevo libro que quiere registrar: ")
        biblioteca = biblioteca_unversitaria(nombre_nuevo_l=nombre_nuevo_l, codigo_l=codigo_ln)
        biblioteca.registrar_nuevo_l()

    elif opcion == '3':
        nombre_libro_e = input("Ingrese el nombre del libro que se va a prestar: ")
        codigo_libro_e = input("Ingrese el codigo del libro que se va a prestar: ")
        estado_libro = int(input("ingrese el estado del libro del 1 al 10: "))
        tiempo_prestamo = int(input("Ingrese el tiempo que se va a prestar el libro en dias (no se puede prestar mas de 30 dias):"))
        biblioteca = biblioteca_unversitaria(nombre_libro_e=nombre_libro_e, codigo_libro_e=codigo_libro_e)
        biblioteca.prestar_libro(estado_libro, tiempo_prestamo)

    else:
        print("Opción no válida. Por favor, ingrese 1, 2 o 3.")
