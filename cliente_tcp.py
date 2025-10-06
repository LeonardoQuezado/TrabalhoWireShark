import socket

def main():
    # Configuração do cliente
    HOST = '192.168.0.14'
    PORT = 5001
    
    # Criar socket TCP
    cliente = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    cliente.connect((HOST, PORT))
    
    print("=== CONVERSOR DE MOEDAS - TCP ===")
    print("Moedas disponíveis: dolar, euro, libra\n")
    
    # Fazer 3 conversões
    for i in range(3):
        print(f"\n--- Conversão {i+1} ---")
        
        # Obter entrada do usuário
        valor = input("Digite o valor em reais (ex: 10): R$ ")
        moeda = input("Digite a moeda desejada: ")
        
        # Enviar requisição
        mensagem = f"{valor},{moeda}"
        cliente.send(mensagem.encode('utf-8'))
        
        # Receber resposta
        resposta = cliente.recv(1024)
        print(f"\nResposta: {resposta.decode('utf-8')}")
    
    cliente.close()
    print("\n\nConexão encerrada.")

if __name__ == "__main__":
    main()