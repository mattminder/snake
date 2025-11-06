from flask import Flask, jsonify, send_from_directory
import random

app = Flask(__name__, static_folder="static")

WIDTH, HEIGHT = 15, 15
snake = [(7, 3), (7, 4), (7, 5)]
direction = "right"
food = (3, 5)



def sample_new_food(snake):
    possible_positions = []

    for row in range(HEIGHT):
        for column in range(WIDTH):
            position = (row, column)
            if not position in snake:
                possible_positions.append(position)
    
    return random.choice(possible_positions)


def update_state():
    global snake
    global direction
    global food

    new_head = find_new_head(snake, direction)

    # if the new head is already in snake, we ate our tail
    if new_head in snake:
        snake = [(7, 3), (7, 4), (7, 5)]
        direction = "right"
        food = (3, 5)
    elif new_head == food:
        new_snake = snake + [new_head]  # snake grows by 1
        food = sample_new_food(new_snake)
        snake = snake + [new_head]
    else:
        snake = snake[1:] + [new_head]


def find_new_head(snake, movement):
    try:
        head_row, head_column = snake[-1]
    except:
        print(snake)
        raise
    # up
    if movement=="up":
        return (head_row - 1) % HEIGHT, head_column

    # down
    if movement=="down":
        return (head_row + 1) % HEIGHT, head_column
    
    # left
    if movement=="left":
        return head_row, (head_column - 1) % WIDTH
    
    # right
    if movement=="right":
        return head_row, (head_column + 1) % WIDTH


def register_movement(new_direction):
    global direction
    direction = new_direction


def state_to_matrix():
    """Takes the STATE and converts it to a matrix that is sent to front-end."""
    matrix = []
    for i in range(HEIGHT):
        row = []
        for j in range(WIDTH):
            if (i, j) in snake:
                row.append(1)
            elif (i, j) == food:
                row.append(2)
            else:
                row.append(0)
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
