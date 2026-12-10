
pipeline {
    agent any

    stages {
        stage('Checkout') {
            steps {
                git branch: 'main',
                    url: 'https://github.com/adembenmansour/jenkins-ci-demo.git'
            }
        }

        stage('Build') {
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
            echo 'CI Pipeline termine avec succes !'
        }
        failure {
            echo 'Le Pipeline a echoue.'
        }
    }
}
