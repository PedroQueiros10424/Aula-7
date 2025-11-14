bebida=input("Qual bebida queres?")
chave=int(input("Quantas chávenas queres?"))
preco2=0
match bebida:
    case "café":
        print("Isso custará",chave*5,"€")
    case"cappuchino":
        print("Isso custará",chave*7,"€")
    case"chocolate":
        print("Isso custará",chave*6,"€")
    case"chá":
        print("Isso custará",chave*4,"€")
    case"Sumo de Laranja":
        print("Isso custará",chave*3,"€")
    case"Milkshake":
        print("Isso custará",chave*8,"€")
    case _:
        print("Não temos essa bebida")
bebide=input("Queres mais alguma bebida?")
if bebide=="sim":
    lili=int(input("Quantas chávenas queres?"))
    bebida2=input("Qual?")
    match bebida:
        case "café":
            print("Isso custará",lili*5,"€")
        case"cappuchino":
            print("Isso custará",lili*7,"€")
        case"chocolate":
            print("Isso custará",lili*6,"€")
        case"chá":

             print("Isso custará",lili*4,"€")
        case "Sumo de Laranja":
            preco3=lili*3
            print("Isso custará",lili*3,"€")
        case "Milkshake":
            preco2=lili*8
            print("Isso custará",lili*8,"€")
        case _:
            print("Não temos essa bebida")
else:
    print("Ok")
