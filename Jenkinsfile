pipeline {
    agent any

    triggers {
        pollSCM('H/2 * * * *')
    }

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

        stage('Build Python simulation') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m compileall -q Simulation tools'
                    } else {
                        bat 'py -3 -m compileall -q Simulation tools'
                    }
                }
            }
        }

        stage('Static analysis') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 -m pylint --persistent=n --fail-under=10.0 Simulation/detection.py Simulation/simulation_esp8266.py'
                    } else {
                        bat 'py -3 -m pylint --persistent=n --fail-under=10.0 Simulation\\detection.py Simulation\\simulation_esp8266.py'
                    }
                }
            }
        }

        stage('Tests and coverage gate') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'mkdir -p reports'
                        sh 'python3 -m pytest -q Simulation/tests --junitxml=reports/pytest.xml --cov=Simulation --cov-branch --cov-fail-under=85 --cov-report=term-missing --cov-report=xml:reports/coverage.xml'
                    } else {
                        bat 'if not exist reports mkdir reports'
                        bat 'py -3 -m pytest -q Simulation/tests --junitxml=reports/pytest.xml --cov=Simulation --cov-branch --cov-fail-under=85 --cov-report=term-missing --cov-report=xml:reports/coverage.xml'
                    }
                }
            }
        }

        stage('Package simulation') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 tools/package_simulation.py --output dist/smart-monitoring-simulation.zip'
                    } else {
                        bat 'py -3 tools\\package_simulation.py --output dist\\smart-monitoring-simulation.zip'
                    }
                }
            }
        }

        stage('Verify package integrity') {
            steps {
                script {
                    if (isUnix()) {
                        sh 'python3 tools/verify_package.py --package dist/smart-monitoring-simulation.zip --checksums dist/SHA256SUMS'
                    } else {
                        bat 'py -3 tools\\verify_package.py --package dist\\smart-monitoring-simulation.zip --checksums dist\\SHA256SUMS'
                    }
                }
            }
        }
    }

    post {
        always {
            junit testResults: 'reports/pytest.xml', allowEmptyResults: true
            archiveArtifacts artifacts: 'reports/coverage.xml,dist/*.zip,dist/SHA256SUMS', allowEmptyArchive: true
        }
    }
}
