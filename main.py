from flask import Flask

app = Flask()

@app.route('')
def index():
    return {'data':{'message':'success !'}}

if __name__ == '__main__':
    app.run()