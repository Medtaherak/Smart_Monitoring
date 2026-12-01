pipeline {
    agent any

    options {
        timeout(time: 15, unit: 'MINUTES')
    }

    environment {
        PIP_DISABLE_PIP_VERSION_CHECK = '1'
    }

    stages {
        stage('Install Python dependencies') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m pip install -r requirements-dev.txt'
                    } else {
                        bat 'py -3 -m pip install -r requirements-dev.txt'
                    }
                }
            }
        }

        stage('Run tests and measure coverage') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'mkdir -p reports'
                        sh 'python3 -m pytest -q Simulation/tests --junitxml=reports/pytest.xml --cov=Simulation --cov-report=term-missing --cov-report=xml:reports/coverage.xml'
                    } else {
                        bat 'if not exist reports mkdir reports'
                        bat 'py -3 -m pytest -q Simulation/tests --junitxml=reports/pytest.xml --cov=Simulation --cov-report=term-missing --cov-report=xml:reports/coverage.xml'
                    }
                }
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/pytest.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/coverage.xml', allowEmptyArchive: true
        }
    }
}
