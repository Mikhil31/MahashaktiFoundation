import sys,functools
from http.server import ThreadingHTTPServer as T,SimpleHTTPRequestHandler as H
class Q(T): request_queue_size=256; daemon_threads=True
class L(H):
    def log_message(s,*a): pass
Q((sys.argv[3] if len(sys.argv)>3 else '127.0.0.1',int(sys.argv[1])),functools.partial(L,directory=sys.argv[2])).serve_forever()
