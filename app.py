import random

def realizar_sorteio_copa():
    
    '''Função principal do simulador da Copa.'''
    
    
    # Armazeno as seleções divididas pelos potes oficiais da FIFA.
    potes_fifa = {
        "Pote 1": ["Catar", "Brasil", "Bélgica", "França", "Argentina", "Inglaterra", "Espanha", "Portugal"],
        "Pote 2": ["Holanda", "Dinamarca", "Alemanha", "México", "Uruguai", "Suíça", "EUA", "Croácia"],
        "Pote 3": ["Senegal", "Irã", "Japão", "Marrocos", "Sérvia", "Polônia", "Coreia do Sul", "Tunísia"],
        "Pote 4": ["Camarões", "Canadá", "Equador", "Arábia Saudita", "Gana", "Gales", "Costa Rica", "Austrália"]
    }
    
    # Crio uma lista com as letras e depois crio os grupos vazios baseados nelas
    letras = ["A", "B", "C", "D", "E", "F", "G", "H"]
    grupos_sorteados = {letra: [] for letra in letras}
    
    # Este é o laço principal. Ele percorre as chaves do dicionário de potes.
    for nome_do_pote, lista_de_times in potes_fifa.items():
        
        # A função shuffle altera a lista original, garantindo a aleatoriedade do sorteio.
        random.shuffle(lista_de_times)
        
        # Após embaralhar o pote, distribuo o time para o respectivo grupo.
        for i, nome_do_grupo in enumerate(grupos_sorteados.keys()):
            time_selecionado = lista_de_times[i]
            grupos_sorteados[nome_do_grupo].append(time_selecionado)
            
    return grupos_sorteados

# Ponto de entrada do programa
if __name__ == "__main__":
    
    # Executo a função central e guardo a tabela resultante.
    tabela_final = realizar_sorteio_copa()
    
    # Imprimo o resultado formatado para o usuário final.
    print("--- RESULTADO OFICIAL DO SORTEIO DA COPA ---")
    for grupo, times in tabela_final.items():
        # O comando join junta os times com um traço entre eles.
        times_formatados = ' | '.join(times)
        print(f"Grupo {grupo}: {times_formatados}")