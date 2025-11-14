velocidade=int(input("A quantos km/h estavas?"))
kilometros=(velocidade-80)*2
if velocidade<=80:
    print("Estás dentro do limite de velocidade legal.")
else:
    print("Estás acima do limite legal de velocidade,vai ser cubrada uma multa de",kilometros,"euros")
