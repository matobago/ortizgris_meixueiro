#!/usr/bin/env python3
"""Static file server; avoids noisy tracebacks when the browser closes a connection early."""

import argparse
import http.server
import socketserver


class QuietRequestHandler(http.server.SimpleHTTPRequestHandler):
    def copyfile(self, source, outputfile):
        try:
            super().copyfile(source, outputfile)
        except BrokenPipeError:
            pass
        except ConnectionResetError:
            pass


def main() -> None:
    parser = argparse.ArgumentParser(description="Serve current directory over HTTP")
    parser.add_argument("--port", "-p", type=int, default=8000)
    parser.add_argument("--bind", "-b", default="127.0.0.1")
    args = parser.parse_args()
    socketserver.TCPServer.allow_reuse_address = True
    with socketserver.TCPServer((args.bind, args.port), QuietRequestHandler) as httpd:
        print(f"Serving http://{args.bind}:{args.port}/  (Ctrl+C to stop)")
        try:
            httpd.serve_forever()
        except KeyboardInterrupt:
            print("\nStopped.")


if __name__ == "__main__":
    main()
