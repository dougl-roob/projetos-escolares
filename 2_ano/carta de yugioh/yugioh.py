from flask import Flask, render_template

yugioh=Flask(__name__)

@yugioh.route('/')
def yugi():
    return render_template('home.html')

@yugioh.route('/Pg1')
def mago():
    return render_template('magoneg.html')

@yugioh.route('/Pg2')
def jaiden():
    return render_template('Pg1.html')

@yugioh.route('/Pg3')
def neos():
    return render_template('neos.html')

@yugioh.route('/Pg4')
def yusei():
    return render_template('Pg2.html')

@yugioh.route('/Pg5')
def poeira():
    return render_template('poeira.html')

@yugioh.route('/Pg6')
def yuma():
    return render_template('Pg3.html')

@yugioh.route('/Pg7')
def numero():
    return render_template('uto.html')

@yugioh.route('/Pg8')
def yuya():
    return render_template('Pg4.html')

@yugioh.route('/Pg9')
def olhos():
    return render_template('olho.html')
