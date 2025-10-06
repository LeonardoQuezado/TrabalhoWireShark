import socket

def main():
    # Configuração do cliente
    HOST = '192.168.0.14'
    PORT = 5000
    
    # Criar socket UDP
    cliente = socket.socket(socket.AF_INET, socket.SOCK_DGRAM)
    
    print("=== CONVERSOR DE MOEDAS - UDP ===")
    print("Moedas disponíveis: dolar, euro, libra\n")
    
    # Fazer 3 conversões (pode fazer mais se quiser)
    for i in range(3):
        print(f"\n--- Conversão {i+1} ---")
        
        # Obter entrada do usuário
        valor = input("Digite o valor em reais (ex: 10): R$ ")
        moeda = input("Digite a moeda desejada: ")
        
        # Enviar requisição
        mensagem = f"{valor},{moeda}"
        cliente.sendto(mensagem.encode('utf-8'), (HOST, PORT))
        
        # Receber resposta
        resposta, _ = cliente.recvfrom(1024)
        print(f"\nResposta: {resposta.decode('utf-8')}")
    
    cliente.close()
    print("\n\nConexão encerrada.")

if __name__ == "__main__":
    main()