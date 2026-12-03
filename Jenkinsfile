pipeline {
    agent { label 'windows-docker' }

    options {
        disableConcurrentBuilds()
    }

    stages {
        stage('Build') {
            steps {
                bat 'docker build -t ev3-flask:%BUILD_NUMBER% .'
            }
        }

        stage('Test') {
            steps {
                bat 'docker run --rm ev3-flask:%BUILD_NUMBER% python -m unittest -v'
            }
        }

        stage('Deploy') {
            steps {
                script {
                    def anterior = bat(
                        script: '@docker ps -aq --filter "name=^/ev3-flask-app$"',
                        returnStdout: true
                    ).trim()

                    if (anterior) {
                        bat 'docker rm -f ev3-flask-app'
                    }
                }

                bat 'docker run -d --name ev3-flask-app -p 127.0.0.1:5000:5000 ev3-flask:%BUILD_NUMBER%'
            }
        }
    }
}
