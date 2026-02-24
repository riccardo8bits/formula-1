from flask import Flask, render_template, request, redirect, url_for, flash
from sqlalchemy.exc import SQLAlchemyError
from models import local_session, Pilotos
from sqlalchemy import select


app = Flask(__name__)
app.config['SECRET_KEY'] = 'ricardo123'

@app.route('/')
def pagina_inicial():
    return render_template('pagina_inicial.html')



@app.route('/pilotos')
def lista_pilotos():
    db_session = local_session
    try:
        sql = select(Pilotos)
        pilotos = db_session.execute(sql).scalars().all()
        return render_template('pilotos.html', pilotos=pilotos)
    except SQLAlchemyError as e:
        print(f'Erro ao consultar pilotos: {e}')
        flash('Erro ao carregar pilotos', 'error')
        return redirect(url_for('pagina_inicial'))
    finally:
        db_session.close()



    




if __name__ == '__main__':
    app.run(debug=True)