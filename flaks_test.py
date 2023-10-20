from flask import Flask, render_template, request, redirect, url_for


app = Flask(__name__)


ValList = []

@app.route("/")

def hello_world():

       return render_template('slider.html')


@app.route("/", methods=["POST"] )
def query(  ):

        print(request.form)
        return redirect(url_for("hello_world"))


if __name__ == '__main__':

    app.run(host='0.0.0.0')
