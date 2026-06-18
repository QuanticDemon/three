from flask import *
import random
app = Flask(__name__)

@app.route('/', methods=["GET","POST"]) 
def main():
    winNumber = random.randint(1,50)
    return render_template('index.html', winNumber = winNumber)

if __name__ == "__main__":
    app.run(debug=True)
