"""Browser GUI for Sorting Lab.

    python gui.py            # opens http://127.0.0.1:8000
    python gui.py 8080       # use another port

The page (Sorting Lab.html) does NO sorting, counting or timing of its own.
It sends the chosen algorithm and the array here, and shows what comes back:

    POST /api/run         {algorithm, array}  -> output, counts, animation frames, explanation
    POST /api/compare     {array}             -> all four algorithms on the same array
    GET  /api/info        algorithm names
    GET  /api/benchmark   results table  (algorithm, input kind, n, comparisons)
    GET  /api/counts      counts table   (measured vs the formula from the sections)

Only the Python standard library is used.
"""
import json
import os
import sys
import threading
import webbrowser
from http.server import BaseHTTPRequestHandler, ThreadingHTTPServer

from algorithms import ALGORITHMS, counting
from animation import MAX_ANIMATED, build_frames, explain
from benchmark import THEORY, run_benchmarks, run_counts
from compare import compare_all
from generator import parse_input

HERE = os.path.dirname(os.path.abspath(__file__))
PAGE = os.path.join(HERE, "Sorting Lab.html")

MAX_ITEMS = 5000          # insertion and quick sort are Theta(n^2) on some inputs


def read_array(payload):
    arr = parse_input(str(payload.get("array", "")))
    if len(arr) > MAX_ITEMS:
        raise ValueError(f"Enter at most {MAX_ITEMS} numbers.")
    return arr


def run_one(payload):
    name = payload.get("algorithm")
    if name not in ALGORITHMS:
        raise ValueError("Choose one of: " + ", ".join(ALGORITHMS))
    arr = read_array(payload)

    result, comparisons, log = ALGORITHMS[name](list(arr))
    steps = counting.sort_counted(list(arr))[1] if name == "Counting Sort" else None
    frames = build_frames(name, arr, result, log)
    return {
        "algorithm": name,
        "n": len(arr),
        "input": arr,
        "sorted": result,
        "correct": result == sorted(arr),
        "comparisons": comparisons,         # None for counting sort
        "steps": steps,                     # 2n + k for counting sort, else None
        "log": log,
        "frames": frames,
        "animated": bool(frames),
        "max_animated": MAX_ANIMATED,
        "explanation": explain(name, arr, comparisons, steps),
        "theory": THEORY[name],
    }


def run_compare(payload):
    return compare_all(read_array(payload))


def counts_rows():
    return [
        {"algorithm": a, "kind": k, "n": n, "measured": m,
         "formula": f, "predicted": p, "ratio": r}
        for a, k, n, m, f, p, r in run_counts()
    ]


def benchmark_rows():
    return [
        {"algorithm": a, "kind": k, "n": n, "comparisons": c}
        for a, k, n, c in run_benchmarks()
    ]


class Handler(BaseHTTPRequestHandler):
    def _send(self, status, body, content_type):
        self.send_response(status)
        self.send_header("Content-Type", content_type)
        self.send_header("Content-Length", str(len(body)))
        self.send_header("Cache-Control", "no-store")
        self.end_headers()
        self.wfile.write(body)

    def _json(self, status, data):
        self._send(status, json.dumps(data).encode("utf-8"), "application/json; charset=utf-8")

    def do_GET(self):
        path = self.path.split("?")[0]
        try:
            if path in ("/", "/index.html"):
                with open(PAGE, "rb") as f:
                    self._send(200, f.read(), "text/html; charset=utf-8")
            elif path == "/api/info":
                self._json(200, {"algorithms": list(ALGORITHMS), "theory": THEORY})
            elif path == "/api/benchmark":
                self._json(200, {"rows": benchmark_rows()})
            elif path == "/api/counts":
                self._json(200, {"rows": counts_rows()})
            else:
                self._json(404, {"error": "Not found."})
        except FileNotFoundError:
            self._json(500, {"error": "Sorting Lab.html is missing next to gui.py."})

    def do_POST(self):
        routes = {"/api/run": run_one, "/api/compare": run_compare}
        handler = routes.get(self.path.split("?")[0])
        if handler is None:
            self._json(404, {"error": "Not found."})
            return
        try:
            length = int(self.headers.get("Content-Length", 0))
            payload = json.loads(self.rfile.read(length) or b"{}")
            self._json(200, handler(payload))
        except (ValueError, json.JSONDecodeError) as err:
            self._json(400, {"error": str(err)})

    def log_message(self, *args):        # keep the terminal quiet
        pass


def serve(port=8000, open_browser=True):
    server = None
    for p in range(port, port + 20):     # use the next free port if this one is busy
        try:
            server = ThreadingHTTPServer(("127.0.0.1", p), Handler)
            break
        except OSError:
            continue
    if server is None:
        raise SystemExit("No free port found.")
    url = f"http://127.0.0.1:{server.server_address[1]}/"
    print(f"Sorting Lab is running at {url}   (Ctrl+C to stop)")
    if open_browser:
        threading.Timer(0.5, lambda: webbrowser.open(url)).start()
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print("\nStopped.")
    finally:
        server.server_close()


if __name__ == "__main__":
    serve(int(sys.argv[1]) if len(sys.argv) > 1 else 8000)
