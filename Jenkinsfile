pipeline {
    agent any
    stages {
        stage('Build') {
            steps {
                sh 'docker build -t flask-devsecops .'
            }
        }
        stage('Test') {
            steps {
                sh 'python3 -m py_compile app.py'
            }
        }
        stage('Documentation') {
            steps {
                sh 'doxygen Doxyfile'
            }
        }
        stage('Deploy') {
            steps {
                sh 'docker rm -f flask-app || true'
                sh 'docker run -d --name flask-app --network devsecops-net -p 5000:5000 flask-devsecops'
                sh 'sleep 3'
            }
        }
        stage('Security Test (OWASP ZAP)') {
            steps {
                sh 'docker rm -f zap-scan || true'
                sh 'docker volume rm zap-wrk || true'
                sh 'docker volume create zap-wrk'
                sh 'docker run -u root --name zap-scan --network devsecops-net -v zap-wrk:/zap/wrk:rw ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://flask-app:5000/hello?name=test -r reporte_zap.html || true'
                sh 'docker cp zap-scan:/zap/wrk/reporte_zap.html . || true'
                sh 'docker rm -f zap-scan || true'
                sh 'docker volume rm zap-wrk || true'
            }
        }
    }
    post {
        always {
            archiveArtifacts artifacts: 'reporte_zap.html, docs/**', allowEmptyArchive: true
        }
    }
}
