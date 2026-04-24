// Jenkinsfile

pipeline {
    agent any

    environment {
        // Environment variables for credentials, Jenkins will inject them securely
        CURA_USERNAME = credentials('cura-username')
        CURA_PASSWORD = credentials('cura-password')
    }

    options {
        // Stops the build if it takes longer than 15 minutes
        // prevents Jenkins agent being stuck on a test that hangs indefinitely
        timeout(time: 15, unit: 'MINUTES')
        // Keeps latest 10 builds for comparison
        buildDiscarder(logRotator(numToKeepStr: '10'))
        disableConcurrentBuilds()
    }

    triggers {
        //Runs automatically on every push to main or any PR branch
        pollSCM('H/5 * * * *')
    }

    stages {

        stage('Checkout') {
            steps {
                checkout scm
            }
        }

        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv venv
                    . venv/bin/activate
                    pip install --upgrade pip
                    pip install -r requirements.txt
                '''
            }
        }

        stage('Run Smoke Tests') {
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -m smoke \
                           --html=reports/smoke_report.html \
                           --self-contained-html \
                           -v
                '''
            }
            //Post stage: we archive the report even if tests fail
            //We want to see what failed, not just that it failed
            post {
                always {
                    archiveArtifacts artifacts: 'reports/smoke_report.html',
                                     allowEmptyArchive: true
                }
            }
        }

        stage('Run Regression Tests') {
            //Run regression only if smoke passed

            when {
                expression { currentBuild.result == null }
            }
            steps {
                sh '''
                    . venv/bin/activate
                    pytest -m regression \
                           --html=reports/regression_report.html \
                           --self-contained-html \
                           -v
                '''
            }
            post {
                always {
                    archiveArtifacts artifacts: 'reports/regression_report.html',
                                     allowEmptyArchive: true
                }
            }
        }

    }

    post {
        success {
            echo "Pipeline passed. All tests green."
        }
        failure {
            echo "Pipeline failed. Check archived reports for details."
            
        }
        always {
            //Clean the workspace after each build
            //Prevents artefacts accumulation between runs
            cleanWs()
        }
    }
}