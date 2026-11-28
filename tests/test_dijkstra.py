import unittest
from meu_grafo_lista_adj_nao_dir import *
import gerar_grafos_teste
from bibgrafo.aresta import Aresta
from bibgrafo.vertice import Vertice
from bibgrafo.grafo_errors import *
from bibgrafo.grafo_json import GrafoJSON
from bibgrafo.grafo_builder import GrafoBuilder

class test_dijkstra(unittest.TestCase):

    def setUp(self):
        self.g_dj = MeuGrafo()

        for vertice in ('A', 'B', 'C', 'D', 'E', 'F', 'G'):
            self.g_dj.adiciona_vertice(vertice)

        arestas = [
            ('a1', 'A', 'C', 2),
            ('a2', 'C', 'B', 1),
            ('a3', 'B', 'D', 5),
            ('a4', 'D', 'E', 2),
            ('a5', 'E', 'F', 3),
        ]

        for rotulo, v1, v2, peso in arestas:
            self.g_dj.adiciona_aresta(rotulo, v1, v2, peso)
            
    def test_dijkstra(self):
        casos = [
            ('A', 'B', (['A', 'C', 'B'], 3)),
            ('A', 'C', (['A', 'C'], 2)),
            ('A', 'D', (['A', 'C', 'B', 'D'], 8)),
            ('A', 'E', (['A', 'C', 'B', 'D', 'E'], 10)),
            ('A', 'F', (['A', 'C', 'B', 'D', 'E', 'F'], 13)),
            ('A', 'A', (['A'], 0)),
            ('A', 'G', None),
            ('E', 'A', (['E', 'D', 'B', 'C', 'A'], 10))
        ]

        for origem, destino, esperado in casos:
            with self.subTest(origem=origem, destino=destino):
                self.assertEqual(
                    self.g_dj.dijkstra(origem, destino),
                    esperado
                )

    def test_dijkstra_vertice_inexistente(self):
        with (self.assertRaises(VerticeInvalidoError)):
            self.g_dj.dijkstra('A', 'Z')

if __name__ == '__main__':
    unittest.main()