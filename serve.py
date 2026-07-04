#!/usr/bin/env python3
"""
Simple HTTP server with Range request support for PMTiles.
Usage:  python3 serve.py [port]   (default: 8080)
"""
import http.server
import os
import sys

class RangeHTTPRequestHandler(http.server.SimpleHTTPRequestHandler):
    """Extends SimpleHTTPRequestHandler with HTTP Range request support."""

    def send_head(self):
        path = self.translate_path(self.path)
        if not os.path.isfile(path):
            return super().send_head()

        range_header = self.headers.get('Range')
        if range_header is None:
            return super().send_head()

        # Parse "bytes=start-end"
        try:
            range_spec = range_header.strip().split('=')[1]
            parts = range_spec.split('-')
            file_size = os.path.getsize(path)
            start = int(parts[0]) if parts[0] else 0
            end = int(parts[1]) if parts[1] else file_size - 1
            end = min(end, file_size - 1)
            content_length = end - start + 1
        except (IndexError, ValueError):
            self.send_error(416, 'Invalid Range header')
            return None

        ctype = self.guess_type(path)
        try:
            f = open(path, 'rb')
        except OSError:
            self.send_error(404, 'File not found')
            return None

        f.seek(start)

        self.send_response(206)
        self.send_header('Content-Type', ctype)
        self.send_header('Content-Range', f'bytes {start}-{end}/{file_size}')
        self.send_header('Content-Length', str(content_length))
        self.send_header('Accept-Ranges', 'bytes')
        self.send_header('Access-Control-Allow-Origin', '*')
        self.end_headers()

        # Return only the requested range
        remaining = content_length
        buf_size = 64 * 1024
        while remaining > 0:
            chunk = f.read(min(buf_size, remaining))
            if not chunk:
                break
            self.wfile.write(chunk)
            remaining -= len(chunk)
        f.close()
        return None

    def do_GET(self):
        f = self.send_head()
        if f:
            try:
                self.copyfile(f, self.wfile)
            finally:
                f.close()


if __name__ == '__main__':
    port = int(sys.argv[1]) if len(sys.argv) > 1 else 8080
    server = http.server.HTTPServer(('', port), RangeHTTPRequestHandler)
    print(f'Serving on http://localhost:{port} (with Range request support)')
    try:
        server.serve_forever()
    except KeyboardInterrupt:
        print('\nShutting down.')
