
pipeline {

    // Utiliser n'importe quel agent Jenkins disponible
    agent any

    // Définir les différentes étapes du pipeline
    stages {

        // ÉTAPE 1 : Récupérer le code source depuis GitHub
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/adembenmansour/jenkins-ci-demo.git'
            }
        }

        // ÉTAPE 2 : Installer les dépendances nécessaires
        stage('Install Dependencies') {
            steps {

                // Créer un environnement virtuel Python
                sh 'python3 -m venv .venv'

                // Installer les bibliothèques du fichier requirements.txt
                sh '.venv/bin/pip install -r requirements.txt'

                // Installer Flake8 pour vérifier la qualité du code
                sh '.venv/bin/pip install flake8'
            }
        }

        // ÉTAPE 3 : Vérifier l'environnement Python
        stage('Build Python') {
            steps {

                // Afficher la version de Python utilisée
                sh '.venv/bin/python --version'
            }
        }

        // ÉTAPE 4 : Exécuter les tests unitaires
        stage('Test') {
            steps {

                // Lancer les tests présents dans test_app.py
                // Vérifier que les fonctions de l'application fonctionnent correctement
                sh '.venv/bin/python -m unittest -v test_app.py'
            }
        }

        // ÉTAPE 5 : Vérifier la qualité du code
        stage('Code Quality') {
            steps {

                // Utiliser Flake8 pour détecter les erreurs de style et de syntaxe
                sh '.venv/bin/flake8 app.py test_app.py'
            }
        }

        // ÉTAPE 6 : Construire l'image Docker
        stage('Build Docker Image') {
            steps {

                // Construire une image Docker appelée jenkins-ci-demo
                sh 'docker build -t jenkins-ci-demo .'
            }
        }

        // ÉTAPE 7 : Déployer automatiquement l'application
        stage('Deploy Application') {
            steps {
                sh '''

                    // Supprimer l'ancien conteneur s'il existe
                    // || true permet de continuer même s'il n'existe pas
                    docker rm -f jenkins-ci-demo || true

                    // Créer et démarrer un nouveau conteneur Docker
                    // -d : exécuter en arrière-plan
                    // --name : donner un nom au conteneur
                    // -p 5000:5000 : connecter le port 5000 de la machine
                    // au port 5000 du conteneur
                    docker run -d \
                        --name jenkins-ci-demo \
                        -p 5000:5000 \
                        jenkins-ci-demo

                    // Attendre 5 secondes pour laisser démarrer l'application
                    sleep 5

                    // Vérifier que l'application répond correctement
                    // en consultant la route /health
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/health').read().decode())"
                '''
            }
        }

        // ÉTAPE 8 : Archiver les résultats du pipeline
        stage('Archive Results') {
            steps {

                // Créer un fichier contenant un message de réussite
                sh 'echo "CI/CD Pipeline completed successfully" > result.txt'

                // Archiver le fichier dans Jenkins
                // fingerprint permet de suivre son utilisation
                archiveArtifacts artifacts: 'result.txt',
                                 fingerprint: true
            }
        }
    }

    // Actions exécutées après la fin du pipeline
    post {

        // Si toutes les étapes réussissent
        success {
            echo 'CI/CD Pipeline termine avec succes !'
            echo 'Application deployee sur le port 5000.'
        }

        // Si une étape échoue
        failure {
            echo 'Le Pipeline a echoue.'
        }
    }
}
