from flask import Flask, render_template, request, redirect, session

app = Flask(__name__)
app.secret_key = '123'

usuarios = []
dados = []

@app.route('/', methods=['GET','POST'])
def login():
    if request.method == 'POST':
        email = request.form['email']
        senha = request.form['senha']
        for u in usuarios:
            if u['email'] == email and u['senha'] == senha:
                session['user'] = u['nome']
                return redirect('/dashboard')
        return render_template('login.html', erro="Email ou senha inválidos")
    return render_template('login.html')

@app.route('/cadastro', methods=['POST'])
def cadastro():
    usuarios.append(request.form)
    return redirect('/')

@app.route('/dashboard')
def dashboard():
    return render_template('dashboard.html', dados=dados)

@app.route('/tabela')
def tabela():
    return render_template('tabela.html', dados=dados)

@app.route('/add', methods=['POST'])
def add():
    dados.append({
        'codigo': len(dados)+1,
        'produto': request.form['produto'],
        'nome': request.form['nome'],
        'qtd': request.form['qtd'],
        'economizado': request.form['economizado'],
        'desperdicio': request.form['desperdicio']
    })
    return redirect('/tabela')

app.run(debug=True)