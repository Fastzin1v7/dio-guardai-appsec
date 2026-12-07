import sqlite3
import unittest
from app import buscar_usuario

class TestBusca(unittest.TestCase):
    def setUp(self):
        self.db = sqlite3.connect(":memory:")
        self.addCleanup(self.db.close)
        self.db.execute("CREATE TABLE usuarios (id INTEGER PRIMARY KEY, nome TEXT)")
        self.db.executemany("INSERT INTO usuarios VALUES (?, ?)", [(1, "Ana"), (2, "D'Ávila")])

    def test_existente(self):
        self.assertEqual(buscar_usuario(self.db, "Ana"), (1, "Ana"))

    def test_apostrofo(self):
        self.assertEqual(buscar_usuario(self.db, "D'Ávila"), (2, "D'Ávila"))

    def test_ausente(self):
        self.assertIsNone(buscar_usuario(self.db, "Bia"))

    def test_valor_literal(self):
        self.assertIsNone(buscar_usuario(self.db, "%"))
        self.assertEqual(self.db.execute("SELECT COUNT(*) FROM usuarios").fetchone(), (2,))

if __name__ == "__main__":
    unittest.main()
