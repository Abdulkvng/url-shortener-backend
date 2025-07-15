from flask import Flask, request, redirect, render_template
import redis

app = Flask(__name__)
r = redis.Redis(host='redis', port=6379, db=0)


@app.route('/')
def home():
    return render_template('index.html')

    
@app.route('/shorten', methods=['POST'])
def shorten_url():
    url = request.form.get('url') or request.get_json().get('url')
    short_id = str(abs(hash(url)))[:6]
    r.set(short_id, url)
    return {'short_url': f"http://localhost:5001/{short_id}"}

@app.route('/<short_id>')
def redirect_url(short_id):
    url = r.get(short_id)
    if url:
        return redirect(url.decode())
    else:
        return {'error': 'URL not found'}, 404


if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5001, debug=True)

