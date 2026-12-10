
# Importer Flask pour créer une application web
# Importer jsonify pour retourner des données au format JSON
from flask import Flask, jsonify

# Créer une nouvelle application Flask
app = Flask(__name__)


# Fonction qui additionne deux nombres
def add(a, b):
    return a + b


# Fonction qui retourne un message de bienvenue
# Elle reçoit un nom en paramètre
def greet(name):
    return f"Hello, {name}!"


# Définir la route de la page principale
# Lorsque l'utilisateur accède à "/", la fonction home() s'exécute
@app.route("/")
def home():
    # Afficher une page HTML contenant les informations du projet
    return """
    <h1>Jenkins CI/CD Project</h1>
    <h2>Application deployed successfullYYYYYYYYYy!</h2>
    <p>Python + Flask + Docker + Jenkins</p>
    <p>2 + 3 = 5</p>
    """


# Définir une route pour vérifier l'état de l'application
# Lorsque l'utilisateur accède à "/health", la fonction health() s'exécute
@app.route("/health")
def health():
    # Retourner les informations de l'application au format JSON
    # "OK" signifie que l'application fonctionne correctement
    return jsonify({
        "status": "OK",
        "application": "Jenkins CI/CD Demo"
    })


# Vérifier si ce fichier est exécuté directement
if __name__ == "__main__":

    # Démarrer le serveur Flask
    # 0.0.0.0 permet l'accès depuis les autres machines du réseau
    # 5000 représente le port utilisé par l'application
    app.run(host="0.0.0.0", port=5000)
