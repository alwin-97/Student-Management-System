from flask import Flask

app = Flask()

# index route
@app.route('')
def index():
    return {'data':{'message':'success !'}}

# run the project
if __name__ == '__main__':
    app.run()

# svevvev   