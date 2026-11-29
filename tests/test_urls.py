import os
import tempfile
import unittest

from src.urls import carregar_urls, normalizar, validar_formato


class TestUrls(unittest.TestCase):
    def test_normalizar(self):
        self.assertEqual(normalizar("  HTTPS://Example.com/ "), "example.com")
        self.assertEqual(normalizar("http://example.com/register"),
                         "example.com/register")

    def test_formato_invalido(self):
        for url in ["", "semponto", "a b.com", "a.com//x", "-a.com", "a.com/x y"]:
            self.assertFalse(validar_formato(url), url)

    def test_carregar_ignora_invalidas_e_estouro_de_limite(self):
        with tempfile.TemporaryDirectory() as tmp:
            caminho = os.path.join(tmp, "urls.txt")
            with open(caminho, "w", encoding="utf-8") as f:
                f.write("a.com/x/y\n\na.com/z\nlixo\na.com/w\nhttp://b.com\n")
            arvore = carregar_urls(caminho)
        self.assertEqual(arvore.links("a.com"), ["/x", "/z"])
        self.assertIn("b.com", arvore)
        self.assertNotIn("a.com/w", arvore)
        self.assertEqual(len(arvore), 5)  # a.com, x, y, z, b.com


if __name__ == "__main__":
    unittest.main()
