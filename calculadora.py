from flask import Flask, render_template, request, redirect, url_for

app = Flask(__name__,static_folder='static')

@app.route('/', methods=['GET', 'POST'])
def login():
    
    if request.method == 'POST':
        
        password = request.form['password']
        
        if password == "123456":
            return redirect(url_for('calculadora'))
        else:
            return "Contraseña incorrecta, intenta de nuevo."

    return render_template('login.html')

@app.route('/index.html', methods=["GET", "POST"])
def calculadora():
    resultado = ""
    if request.method == "POST":
        
        num1 = float(request.form["num1"])
        num2 = float(request.form["num2"])
        operacion = request.form["operacion"]

        if operacion == "suma":
            resultado = num1 + num2
        elif operacion == "resta":
            resultado = num1 - num2
        elif operacion == "multi":
                resultado = num1 * num2
        elif operacion == "divi":
                resultado = num1 / num2 if num2 != 0 else "Syntax Error"
                
    return render_template("index.html", resultado=resultado)

if __name__ == "__main__":
    app.run(debug=True)
    