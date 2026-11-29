import os
import tempfile
import unittest

from src.arvore import ArvoreWeb
from src.cadastro import adicionar_url
from src.conteudo import ler_conteudo


class TestCadastro(unittest.TestCase):
    def setUp(self):
        self.tmp = tempfile.TemporaryDirectory()
        self.arquivo = os.path.join(self.tmp.name, "urls.txt")
        self.pasta = os.path.join(self.tmp.name, "paginas")
        with open(self.arquivo, "w", encoding="utf-8") as f:
            f.write("a.com/x\na.com/y")   # sem \n no final de propósito
        self.banco = ArvoreWeb()
        self.banco.inserir("a.com/x")
        self.banco.inserir("a.com/y")

    def tearDown(self):
        self.tmp.cleanup()

    def test_adicionar_com_paginas_internas_cria_arquivos(self):
        url = adicionar_url(self.banco, "HTTP://B.com/loja/ofertas/",
                            self.arquivo, self.pasta)
        self.assertEqual(url, "b.com/loja/ofertas")
        for pagina in ["b.com", "b.com/loja", "b.com/loja/ofertas"]:
            self.assertIn(pagina, self.banco)
            self.assertIn(pagina, ler_conteudo(self.pasta, pagina))
        with open(self.arquivo, encoding="utf-8") as f:
            self.assertEqual(f.read().splitlines()[-1], "b.com/loja/ofertas")

    def test_erros(self):
        for url in ["", "invalida", "a.com/x"]:       # vazia, formato, duplicada
            with self.assertRaises(ValueError):
                adicionar_url(self.banco, url, self.arquivo, self.pasta)

    def test_limite_de_links_nao_altera_nada(self):
        with self.assertRaises(ValueError):
            adicionar_url(self.banco, "a.com/novo", self.arquivo, self.pasta)
        self.assertNotIn("a.com/novo", self.banco)
        with open(self.arquivo, encoding="utf-8") as f:
            self.assertNotIn("novo", f.read())


if __name__ == "__main__":
    unittest.main()
