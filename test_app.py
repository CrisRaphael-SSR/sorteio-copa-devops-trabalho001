from app import realizar_sorteio_copa

def test_quantidade_grupos():
    resultado = realizar_sorteio_copa()
    # Verifica se a tabela gerada tem tamanho 8 (Grupos de A a H)
    assert len(resultado) == 8 

def test_times_por_grupo():
    resultado = realizar_sorteio_copa()
    # Para cada grupo gerado, verifica se o tamanho da lista é 4
    for grupo in resultado.values():
        assert len(grupo) == 4