
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/adembenmansour/jenkins-ci-demo.git'
            }
        }

        stage('Install Dependencies') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install -r requirements.txt'
                sh '.venv/bin/pip install flake8'
            }
        }

        stage('Build Python') {
            steps {
                sh '.venv/bin/python --version'
            }
        }

        stage('Test') {
            steps {
                sh '.venv/bin/python -m unittest -v test_app.py'
            }
        }

        stage('Code Quality') {
            steps {
                sh '.venv/bin/flake8 app.py test_app.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t jenkins-ci-demo .'
            }
        }

        stage('Deploy Application') {
            steps {
                sh '''
                    # Remove the old container if it exists
                    docker rm -f jenkins-ci-demo || true

                    # Start the new container
                    docker run -d \
                        --name jenkins-ci-demo \
                        -p 5000:5000 \
                        jenkins-ci-demo

                    # Wait for the application
                    sleep 5

                    # Check application health
                    python3 -c "import urllib.request; print(urllib.request.urlopen('http://localhost:5000/health').read().decode())"
                '''
            }
        }

        stage('Archive Results') {
            steps {
                sh 'echo "CI/CD Pipeline completed successfully" > result.txt'

                archiveArtifacts artifacts: 'result.txt',
                                 fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline termine avec succes !'
            echo 'Application deployee sur le port 5000.'
        }

        failure {
            echo 'Le Pipeline a echoue.'
        }
    }
}
