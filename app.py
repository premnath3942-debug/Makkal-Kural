from flask import Flask, render_template, request, redirect

app = Flask(__name__)

complaints = []

@app.route('/')
def home():
    return render_template('index.html')

@app.route('/complaint', methods=['GET', 'POST'])
def complaint():
    if request.method == 'POST':
        name = request.form.get('name', '')
        phone = request.form.get('phone', '')
        category = request.form.get('category', '')
        problem = request.form.get('problem', '')
        complaints.append((name, phone, category, problem))
        return redirect('/')
    return render_template('complaint.html')

@app.route('/admin')
def admin():
    return render_template('admin.html', complaints=complaints)

if __name__ == '__main__':
    app.run()
