import unittest

from app import app


class TestSaludo(unittest.TestCase):
    def test_saludo_con_nombre(self):
        cliente = app.test_client()
        respuesta = cliente.get("/hello?name=Carlos")

        self.assertEqual(respuesta.status_code, 200)
        self.assertEqual(respuesta.get_data(as_text=True), "Hola, Carlos!")


if __name__ == "__main__":
    unittest.main()
