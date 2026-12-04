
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

                sh 'mkdir -p docs && echo "# Documentacion tecnica generada automaticamente" > docs/README.md'

            }

        }

        stage('Deploy') {

            steps {

                sh 'docker rm -f flask-app || true'

                sh 'docker run -d --name flask-app --network devsecops-net -p 5000:5000 flask-devsecops'

            }

        }

        stage('Security Test (OWASP ZAP)') {

            steps {

                sh 'docker run --rm --network devsecops-net -v $(pwd):/zap/wrk/:rw ghcr.io/zaproxy/zaproxy:stable zap-baseline.py -t http://flask-app:5000/hello?name=test -r reporte_zap.html || true'

            }

        }

    }

    post {

        always {

            archiveArtifacts artifacts: 'reporte_zap.html, docs/**', allowEmptyArchive: true

        }

    }

}

