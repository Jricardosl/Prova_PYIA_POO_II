# [PYIA-A12]  Crie uma classe base chamada Veiculo que tenha um método
# chamado movimentar. Este método deve imprimir a 
# mensagem "Veículo está em movimento." para indicar que qualquer 
# veículo está em movimento. Em seguida, crie duas subclasses chamadas 
# Carro e Moto que herdem de Veiculo. Dentro de cada uma 
# dessas subclasses, sobrescreva o método movimentar para 
# imprimir mensagens específicas para cada tipo de veículo. 
# Na classe Carro, o método movimentar deve
# imprimir "Carro está dirigindo.", enquanto na classe Moto, 
# o método deve imprimir "Moto está acelerando."


# prova_poo2.py

# Classe base
class Veiculo:
    def movimentar(self):
        print("Veículo está em movimento.")

# Subclasse Carro herdando de Veiculo
class Carro(Veiculo):
    def movimentar(self):
        print("Carro está dirigindo.")

# Subclasse Moto herdando de Veiculo
class Moto(Veiculo):
    def movimentar(self):
        print("Moto está acelerando.")

#Executando:
if __name__ == "__main__":
    veiculo = Veiculo()
    carro = Carro()
    moto = Moto()

    veiculo.movimentar()
    carro.movimentar()
    moto.movimentar()
