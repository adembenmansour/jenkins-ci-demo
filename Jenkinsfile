
pipeline {
    agent any

    stages {

        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/adembenmansour/jenkins-ci-demo.git'
            }
        }

        stage('Build Python') {
            steps {
                sh 'python3 --version'
                sh 'python3 app.py'
            }
        }

        stage('Test') {
            steps {
                sh 'python3 -m unittest -v test_app.py'
            }
        }

        stage('Code Quality') {
            steps {
                sh 'python3 -m venv .venv'
                sh '.venv/bin/pip install flake8'
                sh '.venv/bin/flake8 app.py test_app.py'
            }
        }

        stage('Build Docker Image') {
            steps {
                sh 'docker build -t jenkins-ci-demo .'
            }
        }

        stage('Run Docker Container') {
            steps {
                sh 'docker run --rm jenkins-ci-demo'
            }
        }

        stage('Archive Results') {
            steps {
                sh 'echo "CI Pipeline completed successfully" > result.txt'
                archiveArtifacts artifacts: 'result.txt',
                                 fingerprint: true
            }
        }
    }

    post {
        success {
            echo 'CI/CD Pipeline termine avec succes !'
        }

        failure {
            echo 'Le Pipeline a echoue.'
        }
    }
}
