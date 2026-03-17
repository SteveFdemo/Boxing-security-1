# main.py
from wsgiref.simple_server import make_server
from wsgiref.validate import validator

from multipart.multipart import parse_options_header
from bs4 import BeautifulSoup
import urllib.request

def simple_app(environ, start_response):
    content_type, params = parse_options_header(environ["CONTENT_TYPE"])

    start_response("200 OK", [("Content-type", content_type)])
    remote_url = params.get('site1')
    with urllib.request.urlopen(remote_url) as response:
        html_bytes = response.read()
        html_text = html_bytes.decode('utf-8')
        soup = BeautifulSoup(html_text)
        # todo: process the 'soup', but we never get this far
    return [b"Ok"]


httpd = make_server("", 8123, validator(simple_app))
print("Serving on port 8123...")
httpd.serve_forever()
