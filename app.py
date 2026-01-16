from garazas import Garazas

garazas = Garazas()

if __name__ == "__main__":
    auto = Garazas()
    
#pakeitimas patikrinti Git
while True:
    veiksmas = int(input("1 - ivesti auto, 2 - ivesti elektro, 3 - perziureti, 4 - iseiti :"))

    match veiksmas:
        case 1:
            garazas.prideti_auto()
        case 2:
            garazas.prideti_elektro()
        case 3:
            garazas.atvaizduoti_auto()
        case 4:
            break