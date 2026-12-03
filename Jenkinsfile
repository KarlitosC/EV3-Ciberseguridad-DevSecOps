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

        stage('Analyze') {
            steps {
                script {
                    def scannerHome = tool 'SonarScanner'

                    withSonarQubeEnv('SonarLocal') {
                        bat """
                            @"${scannerHome}\\bin\\sonar-scanner.bat" -Dsonar.projectKey=EF11-Flask -Dsonar.sources=app.py -Dsonar.tests=test_app.py -Dsonar.python.version=3.12
                        """
                    }
                }
            }
        }
        
        stage('Security Test') {
            steps {
                dir("analisis-dc/${env.BUILD_NUMBER}") {
                    bat 'docker run --rm ev3-flask:%BUILD_NUMBER% python -m pip freeze > requirements.txt'

                    dependencyCheck(
                        odcInstallation: 'DC12',
                        nvdCredentialsId: 'nvd-api-key',
                        additionalArguments: '--project EF11-Flask --scan requirements.txt --enableExperimental --format HTML --format XML --out . --nvdApiDelay 6000'
                    )

                    archiveArtifacts artifacts: 'dependency-check-report.html,dependency-check-report.xml'
                    dependencyCheckPublisher pattern: 'dependency-check-report.xml'
                }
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
                stage('ZAP') {
            steps {
                dir("zap-${env.BUILD_NUMBER}") {
                    bat 'copy /Y "..\\zap-plan.yaml" zap-plan.yaml'

                    script {
                        def resultado = bat(
                            script: 'docker run --rm --network container:ev3-flask-app -v "%CD%:/zap/wrk:rw" ghcr.io/zaproxy/zaproxy:stable zap.sh -cmd -autorun /zap/wrk/zap-plan.yaml',
                            returnStatus: true
                        )

                        if (fileExists('reporte-zap.html')) {
                            archiveArtifacts artifacts: 'reporte-zap.html'
                        }
                        if (resultado != 0 || !fileExists('reporte-zap.html')) {
                            error("Revisar la salida de ZAP. Código: ${resultado}")
                        }
                    }
                }
            }
        }
    }
}
