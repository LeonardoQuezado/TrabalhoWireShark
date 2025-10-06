import socket
import random

def gerar_cotacao():
    """Gera uma cotação aleatória para simulação"""
    return round(random.uniform(4.5, 6.0), 2)

def converter_moeda(valor, moeda):
    """Converte o valor em reais para a moeda especificada"""
    cotacoes = {
        'dolar': gerar_cotacao(),
        'euro': gerar_cotacao() * 1.1,
        'libra': gerar_cotacao() * 1.3
    }
    
    if moeda.lower() in cotacoes:
        cotacao = cotacoes[moeda.lower()]
        resultado = valor / cotacao
        return f"R$ {valor:.2f} = {resultado:.2f} {moeda.upper()} (cotação: {cotacao:.2f})"
    else:
        return "Moeda não suportada. Use: dolar, euro ou libra"

def main():
    # Configuração do servidor
    HOST = '192.168.0.14'
    PORT = 5001
    
    # Criar socket TCP
    servidor = socket.socket(socket.AF_INET, socket.SOCK_STREAM)
    servidor.bind((HOST, PORT))
    servidor.listen(1)
    
    print(f"Servidor TCP rodando em {HOST}:{PORT}")
    print("Aguardando conexão...\n")
    
    conexao, endereco_cliente = servidor.accept()
    print(f"Cliente conectado: {endereco_cliente}\n")
    
    while True:
        # Receber dados do cliente
        dados = conexao.recv(1024)
        
        if not dados:
            break
        
        mensagem = dados.decode('utf-8')
        print(f"Requisição recebida: {mensagem}")
        
        # Processar requisição
        try:
            partes = mensagem.split(',')
            valor = float(partes[0])
            moeda = partes[1].strip()
            
            resposta = converter_moeda(valor, moeda)
            print(f"Enviando resposta: {resposta}\n")
            
        except (ValueError, IndexError):
            resposta = "Erro: formato inválido. Use: valor,moeda"
        
        # Enviar resposta
        conexao.send(resposta.encode('utf-8'))
    
    conexao.close()
    servidor.close()
    print("Conexão encerrada.")

if __name__ == "__main__":
    main()