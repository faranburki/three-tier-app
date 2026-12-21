pipeline {
    agent any

    environment {
        APP_URL = 'http://localhost'
        VENV    = '/opt/selenium-venv'
    }

    stages {
        stage('Checkout') {
            steps {
                checkout scm
                sh 'ls -la'
            }
        }
        stage('Build Images') {
            steps {
                sh 'docker compose build'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker compose up -d'
                sh 'docker compose ps'
            }
        }
        stage('Wait for App') {
            steps {
                sh '''
                    for i in $(seq 1 30); do
                        if curl -sf $APP_URL/api/health; then echo; echo "App is up"; exit 0; fi
                        echo "Waiting for app... ($i)"; sleep 2
                    done
                    echo "App did not start"; exit 1
                '''
            }
        }
        stage('Selenium Tests') {
            steps {
                sh '$VENV/bin/python -m pytest tests -v'
            }
        }
    }

    post {
        success { echo 'Pipeline finished: app deployed and all Selenium tests passed.' }
        failure { echo 'Pipeline failed. Check the stage logs above.' }
        always  { sh 'docker compose ps' }
    }
}
