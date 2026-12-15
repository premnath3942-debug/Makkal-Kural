from flask import Flask, render_template, request

app = Flask(__name__)
complaints_list = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/complaint', methods=['GET', 'POST'])
def complaint():
    if request.method == 'POST':
        name = request.form['name']
        category = request.form['category']
        desc = request.form['description']
        complaints_list.append({'name': name, 'category': category, 'desc': desc})
        return f"Vanakkam {name}! Ungal {category} complaint vaangikittom."
    return render_template('complaint.html')

@app.route('/admin')
def admin():
    return render_template('admin.html', complaints=complaints_list)
import os
if __name__ == '__main__':
    port = int(os.environ.get("PORT", 5000))
    app.run(host="0.0.0.0", port=port, debug=True)