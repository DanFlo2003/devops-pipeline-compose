import json
import os
import time
import unittest

from urllib.request import urlopen
from urllib.error import HTTPError


BASE_URL = os.getenv(
    "BASE_URL",
    "http://backend:5000"
)


class TestAPI(unittest.TestCase):

    def test_inicio(self):

        with urlopen(
            BASE_URL + "/",
            timeout=5
        ) as response:

            data = json.load(response)

            self.assertEqual(
                response.status,
                200
            )

            self.assertEqual(
                data["estado"],
                "funcionando"
            )

    def test_health(self):

        with urlopen(
            BASE_URL + "/health",
            timeout=5
        ) as response:

            data = json.load(response)

            self.assertEqual(
                response.status,
                200
            )

            self.assertEqual(
                data["status"],
                "ok"
            )

    def test_recurso_inexistente(self):

        with self.assertRaises(
            HTTPError
        ) as error:

            urlopen(
                BASE_URL + "/inexistente",
                timeout=5
            )

        self.assertEqual(
            error.exception.code,
            404
        )


if __name__ == "__main__":

    for intento in range(10):

        try:

            urlopen(
                BASE_URL + "/health",
                timeout=2
            ).close()

            break

        except Exception:

            print(
                "Esperando backend...",
                flush=True
            )

            time.sleep(2)

    unittest.main(
        verbosity=2
    )
