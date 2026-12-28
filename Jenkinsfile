pipeline {
    agent any

    stages {
        stage('Setup Python Environment') {
            steps {
                sh '''
                    python3 -m venv venv
                    venv/bin/pip install --upgrade pip
                    venv/bin/pip install -r requirements.txt
                '''
            }
        }

        stage('Install Playwright Browsers') {
            steps {
                sh 'venv/bin/playwright install chromium'
            }
        }

        stage('Run Pytest Suite') {
            steps {
                sh 'venv/bin/pytest --reruns 2 --reruns-delay 3 --junitxml=test-results.xml'
            }
        }
    }

    post {
        always {
            junit allowEmptyResults: true, testResults: 'test-results.xml'
            archiveArtifacts artifacts: 'report.html', allowEmptyArchive: true
        }
        success {
            echo 'All Playwright API and UI tests passed successfully!'
        }
        failure {
            echo 'Some tests failed. Check Test Result or report.html in Build Artifacts.'
        }
    }
}
