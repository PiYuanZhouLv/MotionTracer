import flask

app = flask.Flask(__name__, template_folder='static')

@app.route('/')
@app.route('/<path:path>')
def giveback(path='index.html'):
    if path.endswith('/'):
        path = path + 'index.html'
    if '.' not in path.rsplit('/')[-1]:
        path = path + '.html'
    return app.send_static_file(path)

if __name__ == '__main__':
    import os
    if not all(map(os.path.exists, ('cert/cert.pem', 'cert/key.pem'))):
        print("You don't have generated cert yet!")
        exit(-1)
    app.run(host='0.0.0.0', port=443, ssl_context=('cert/cert.pem', 'cert/key.pem'))
