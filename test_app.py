from app import realizar_sorteio_copa

# 1. Teste dos 8 Grupos
def test_quantidade_grupos():
    resultado = realizar_sorteio_copa()
    assert len(resultado) == 8 

# 2. Teste dos 4 Times
def test_times_por_grupo():
    resultado = realizar_sorteio_copa()
    for grupo in resultado.values():
        assert len(grupo) == 4 

# 3. Teste Anti-Clone (Nenhum time duplicado)
def test_times_unicos():
    resultado = realizar_sorteio_copa()
    todos_os_times = []
    for grupo in resultado.values():
        todos_os_times.extend(grupo)
    # A função 'set' remove repetidos. Se o total for 32, não há clones.
    assert len(set(todos_os_times)) == 32

# 4. Teste de Tipo dos Times (Tudo é texto)
def test_times_sao_textos():
    resultado = realizar_sorteio_copa()
    for grupo in resultado.values():
        for time in grupo:
            assert isinstance(time, str)

# 5. Teste da presença do Brasil (Verifica se o Brasil foi sorteado)
def test_presenca_brasil():
    resultado = realizar_sorteio_copa()
    brasil_sorteado = False
    for grupo in resultado.values():
        if "Brasil" in grupo:
            brasil_sorteado = True
            break
    assert brasil_sorteado == True

# 6. Teste de Aleatoriedade (Sorteios diferentes)
def test_sorteios_sao_aleatorios():
    sorteio_1 = realizar_sorteio_copa()
    sorteio_2 = realizar_sorteio_copa()
    # Confirma que rodar o código duas vezes gera grupos diferentes
    assert sorteio_1 != sorteio_2