/*
 * Jenkinsfile — Declarative CI Pipeline
 *
 * This pipeline is triggered automatically when code is pushed
 * to the connected GitHub repository via a webhook.
 *
 * Stages:
 *   1. Clone Repository
 *   2. Install Dependencies
 *   3. Run Automated Tests
 *
 * Post-actions report the build result (SUCCESS / FAILURE).
 */

pipeline {
    agent any

    stages {

        stage('Clone Repository') {
            steps {
                // Jenkins automatically checks out the repo when
                // the job is configured with the Git SCM plugin.
                checkout scm
            }
        }

        stage('Install Dependencies') {
            steps {
                // Create a virtual environment and install requirements
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest --verbose --junitxml=reports/results.xml
                '''
            }
        }
    }

    post {
        always {
            // Archive the JUnit XML report so Jenkins can display
            // test results in the build dashboard.
            junit allowEmptyResults: true, testResults: 'reports/results.xml'

            echo '======================================'
            echo "  Build Result: ${currentBuild.currentResult}"
            echo '======================================'
        }
        success {
            echo '✅ All tests passed! Build is GREEN.'
        }
        failure {
            echo '❌ Some tests failed. Build is RED.'
        }
    }
}
