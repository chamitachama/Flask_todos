from flask import Flask, jsonify, request


app = Flask(__name__)

todos = [
    { "label": "My first task", "done": True },
    { "label": "My second task", "done": False }
]

@app.route('/todos', methods=['GET'])
def hello():
    
    json_todos = jsonify(todos)
    return json_todos

@app.route('/todos', methods=['POST'])
def add_new_task():
    request_body = request.json_todos
    print ('Incoming request...', request_body)
    todos.append(request_body)
    return jsonify(todos)

@app.route('/todos/<int:position>', methods=['DELETE'])
def delete_task(position):
    deleted = todos.pop(position)
    return todos

if __name__ == '__main__':
  app.run(host='0.0.0.0', port=3245, debug=True)

