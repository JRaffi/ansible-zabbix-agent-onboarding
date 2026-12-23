"""A Zabbix API that answers every lookup but dies on the write.

run.sh points the playbook at it to prove that a failed host.create ends in a
failed run, not in "was created in Zabbix".
"""
import json
from http.server import BaseHTTPRequestHandler, HTTPServer

LOOKUPS = {
    "hostgroup.get": [{"groupid": "2", "name": "Linux servers"}],
    "template.get": [{"templateid": "1", "host": "Linux by Zabbix agent active"}],
    "host.get": [],
}


class Handler(BaseHTTPRequestHandler):
    def do_POST(self):
        request = json.loads(self.rfile.read(int(self.headers["Content-Length"])))
        known = request["method"] in LOOKUPS
        body = json.dumps({"jsonrpc": "2.0", "id": request["id"],
                           "result": LOOKUPS[request["method"]]}).encode() if known else b"broken"
        self.send_response(200 if known else 500)
        self.send_header("Content-Type", "application/json" if known else "text/plain")
        self.send_header("Content-Length", str(len(body)))
        self.end_headers()
        self.wfile.write(body)

    def log_message(self, *args):
        pass


HTTPServer(("127.0.0.1", 9999), Handler).serve_forever()
