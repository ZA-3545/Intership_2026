from http.server import HTTPServer, BaseHTTPRequestHandler
import json
import urllib.parse

students = [
    {"id": 1, "name": "Ali"},
    {"id": 2, "name": "Zain"}
]

class CRUD(BaseHTTPRequestHandler):

    def do_GET(self):
        if self.path=='/students':
            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(students).encode())
        
        elif self.path.startswith('/student'):
            query=urllib.parse.urlparse(self.path).query
            params=urllib.parse.parse_qs(query)

            student_id=int(params.get("id" , [0])[0])

            student=next((s for s in students if s["id"]==student_id),None)

            self.send_response(200)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(student if student else {"error": "not found"}).encode())
        else:
            self.send_response(404)
            self.end_headers()
        
    def do_POST(self):
        if self.path=='/student':
            length=int(self.headers['Content-Length'])
            data=json.loads(self.rfile.read(length))

            new_student={
                "id":len(students)+1,
                "name":data["name"]
            }

            students.append(new_student)

            self.send_response(201)
            self.send_header("Content-type", "application/json")
            self.end_headers()

            self.wfile.write(json.dumps(new_student).encode())


    
    def do_PUT(self):
        if self.path.startswith('/student'):
            length=int(self.headers['Content-length'])
            data=json.loads(self.rfile.read(length))

            query=urllib.parse.urlparse(self.path).query
            params=urllib.parse.parse_qs(query)

            student_id=int(params.get("id", [0])[0])

            for s in students:
                if s["id"]==student_id:
                    s["name"]=data["name"]

                self.send_response(200)
                self.send_header("Content-type", "application/json")
                self.end_headers()

                self.wfile.write(json.dumps(s).encode())
                return

            self.send_response(404)
            self.end_headers()
        
    def do_DELETE(self):
        if self.path.startswith("/student"):
            query=urllib.parse.urlparse(self.path).query
            params=urllib.parse.parse_qs(query)

            student_id=int(params.get("id" , [0])[0])

            for s in students:
                if s["id"] == student_id:
                    students.remove(s)

                    self.send_response(200)
                    self.send_header("Content-type", "application/json")
                    self.end_headers()

                    self.wfile.write(json.dumps({"message": "deleted"}).encode())
                    return
        self.send_response(404)
        self.end_headers()
       


PORT = 8000
server = HTTPServer(("0.0.0.0", PORT), CRUD)

print(f"Server running at http://localhost:{PORT}")
server.serve_forever()
