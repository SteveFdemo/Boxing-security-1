Simple code for demonstrating a vulnerability.

Install dependencies using Requirements.txt

Start the server with `python main.py`

Test with curl or Postman:
   $ curl -v -H $'Content-Type: application/x-www-form-urlencoded;' -F site1=example.com -F upload=@picture.png 'http://localhost:8123/'

A security vulnerability was reported in the full program. This repo
has a simplified version of the full program, which the security team
has confirmed has the vuln. Under investigation.
