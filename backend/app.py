from http.server import BaseHTTPRequestHandler, HTTPServer
import json


class Handler(BaseHTTPRequestHandler):

    def do_GET(self):

        if self.path == "/":

            response = {
                "aplicacion": "DevOps Demo",
                "estado": "funcionando"
            }

            self.send_response(200)

        elif self.path == "/health":

            response = {
                "status": "error"
            }

            self.send_response(200)

        else:

            response = {
                "error": "Recurso no encontrado"
            }

            self.send_response(404)

        self.send_header(
            "Content-Type",
            "application/json"
        )

        self.end_headers()

        self.wfile.write(
            json.dumps(response).encode()
        )


server = HTTPServer(
    ("0.0.0.0", 5000),
    Handler
)

print(
    "Servidor iniciado en puerto 5000",
    flush=True
)

server.serve_forever()
