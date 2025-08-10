nombre="Henry"
salario=1000
edad="29"
compañia="Mall"
var_edad=int(edad)
print(var_edad)
if var_edad<30:
    bono = salario * .05
    bonofinal = pow(bono, 2) + bono
    print("Usted tiene un bono del 5% en el mes diciembre", bonofinal)
else:
    bono=salario*.10
    bonofinal=pow(bono,2)+bono
    print("Usted tiene un bono de 10% en el mes de diciembre",bonofinal)
