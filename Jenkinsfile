// ไปป์ไลน์ CI ของแอปลิงก์สั้น (declarative pipeline) — โครงตั้งต้นของ lab บทที่ 5
// ไฟล์นี้ผ่าน declarative linter แล้ว รันได้ทันที แต่แต่ละ stage ยังแค่พิมพ์ข้อความ
// เติมงานตามคอมเมนต์ที่มีหมายเลขทีละข้อ แล้ว commit + สั่ง build ดูผลใน Jenkins ทุกครั้ง
pipeline {
    agent any

    options {
        timeout(time: 15, unit: 'MINUTES')
        buildDiscarder(logRotator(numToKeepStr: '20'))
        disableConcurrentBuilds()
        skipDefaultCheckout() // ดึงโค้ดเองใน stage Checkout
    }
    triggers {
        pollSCM('H/5 * * * *')
    }

    environment {
        IMAGE_NAME = 'shortener'
    }

    stages {
        stage('Checkout') {
            steps {
                script {
                    def scmVars = checkout scm
                    env.GIT_SHORT = scmVars.GIT_COMMIT.substring(0, 7)
                    env.IMAGE_TAG = "${env.BUILD_NUMBER}-${env.GIT_SHORT}"
                }
                echo "จะ build image ${IMAGE_NAME}:${IMAGE_TAG}"
                }
            }

        stage('Lint') {
            agent {
                docker {
                    image 'python:3.12-slim'
                    reuseNode true
                }
            }
            steps {
                sh '''
                    python -m venv .venv
                    .venv/bin/pip install -q --no-cache-dir --disable-pip-version-check -r requirements-dev.txt
                    .venv/bin/ruff check .
                    .venv/bin/ruff format --check .
                '''
            }
        }

        stage('Test') {
            agent {
                docker {
                    image 'python:3.12-slim'
                    reuseNode true
                }
            }
            steps {
                sh 'rm -rf reports && .venv/bin/pytest --junitxml=reports/junit.xml --cov-report=xml:reports/coverage.xml'
            }
            post {
                always {
                    junit 'reports/junit.xml'
                    archiveArtifacts allowEmptyArchive: true, artifacts: 'reports/coverage.xml'
                }
            }
        }

        stage('Build Image') {
            steps {
                sh 'docker build -t ${IMAGE_NAME}:${IMAGE_TAG} .'
            }
        }
    }

    post {
        success {
            echo "สำเร็จ: ได้ image ${IMAGE_NAME}:${IMAGE_TAG}"
        }
        failure {
            echo "ล้มเหลว: build #${BUILD_NUMBER} ไม่ผ่าน ดูว่า stage ไหนเป็นสีแดงแล้วเปิด log ของ stage นั้น"
        }
        always {
            echo "จบ build #${BUILD_NUMBER} ใช้เวลา ${currentBuild.durationString}"
        }
    }
}
