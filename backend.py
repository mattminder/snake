from flask import Flask, jsonify, send_from_directory

app = Flask(__name__, static_folder="static")


snake = [
    (0, 0),
    (1, 0),
    (2, 0)
]
rows = 15
cols = 15

def update_state():
    """Updates the state, called every 200ms."""
    # for now, only move right
    global snake
    x, y = snake[0]
    new_head = (x, y + 1)
    snake = [new_head] + snake[:-1]


def register_movement(new_direction):
    """Saves the new direction to the global variable."""
    print(new_direction)


def state_to_matrix():
    """Creates a matrix with the play-field to be sent to the front-end.
    
    The values in the matrix are:
    0: Empty field
    1: Field occupied by snake
    2: Field occupied by food
    """
    matrix = []
    for row_index in range(rows):
        row = []
        for column_index in range(cols):
            if (row_index, column_index) in snake:
                element = 1
            else:
                element = 0

            row.append(element)
        matrix.append(row)
    return matrix


# Don't touch the code after here!
# The @app.route makes sure that we can call the Python-functions by clicking 
# something in the browser.
@app.route("/")
def serve_index():
    """This is called when we first open the website and renders the index.html file."""
    return send_from_directory("static", "index.html")

@app.route("/get_state", methods=["GET"])
def get_state():
    """Does a "step" in the game and sends the new state to the front-end.
    
    This method is invoked every 200ms.
    """
    update_state()
    as_matrix = state_to_matrix()
    return jsonify(as_matrix)

@app.route("/move_up", methods=["POST"])
def move_up():
    """This is called when we press the "up"-arrow in the front-end."""
    register_movement("up")
    return ("", 204)

@app.route("/move_down", methods=["POST"])
def move_down():
    """This is called when we press the "down"-arrow in the front-end."""
    register_movement("down")
    return ("", 204)

@app.route("/move_left", methods=["POST"])
def move_left():
    """This is called when we press the "left"-arrow in the front-end."""
    register_movement("left")
    return ("", 204)

@app.route("/move_right", methods=["POST"])
def move_right():
    """This is called when we press the "right"-arrow in the front-end."""
    register_movement("right")
    return ("", 204)

# This part starts the app when we run "python <script_name.py>"
if __name__ == "__main__":
    app.run(debug=True, port=5050)
