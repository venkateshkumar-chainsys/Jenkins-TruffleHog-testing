
pipeline {

    agent any

    options {
        timestamps()
        skipDefaultCheckout(true)
    }

    environment {

        // DEMO ONLY: Fake hardcoded credentials
        DB_USERNAME = 'admin'
        DB_PASSWORD = 'ProductionDB@2026!Secure'

        // DEMO ONLY: Fake AWS credentials
        AWS_ACCESS_KEY_ID = 'AKIAIOSFODNN7EXAMPLE'
        AWS_SECRET_ACCESS_KEY = 'wJalrXUtnFEMI/K7MDENG/bPxRfiCYEXAMPLEKEY'

        // DEMO ONLY: Fake API token
        API_TOKEN = 'ghp_0123456789abcdef0123456789abcdef0123'

        APP_IMAGE = 'jenkins-trufflehog-demo'
    }

    stages {

        // =====================================
        // STAGE 1: CHECKOUT
        // =====================================

        stage('Git Checkout') {
            steps {
                echo 'Checking out application source code...'

                checkout scm
            }
        }

        // =====================================
        // STAGE 2: TRUFFLEHOG SCANNING
        // =====================================

        stage('TruffleHog Secret Scanning') {
            steps {
                echo 'Starting TruffleHog security scan...'

                sh '''
                    set -eu

                    echo "Pulling official TruffleHog image..."

                    docker pull trufflesecurity/trufflehog:latest

                    echo "Scanning Jenkins workspace..."

                    docker run --rm \
                      -v "$WORKSPACE:/workdir:ro" \
                      trufflesecurity/trufflehog:latest \
                      filesystem \
                      --fail \
                      --fail-on-scan-errors \
                      /workdir

                    echo "No secrets detected."
                '''
            }
        }

        // =====================================
        // STAGE 3: BUILD APPLICATION IMAGE
        // =====================================

        stage('Build Docker Image') {
            steps {
                echo 'Building application Docker image...'

                sh '''
                    docker build \
                      -t ${APP_IMAGE}:${BUILD_NUMBER} \
                      .
                '''
            }
        }

        // =====================================
        // STAGE 4: RUN APPLICATION CONTAINER
        // =====================================

        stage('Run Application Container') {
            steps {
                echo 'Starting application container...'

                sh '''
                    docker run --rm \
                      --name ${APP_IMAGE}-${BUILD_NUMBER} \
                      ${APP_IMAGE}:${BUILD_NUMBER}
                '''
            }
        }
    }

    // =====================================
    // POST BUILD ACTIONS
    // =====================================

    post {

        success {
            echo '''
            ====================================
            PIPELINE SUCCESS
            TruffleHog scan passed.
            Docker image built.
            Application executed.
            ====================================
            '''
        }

        failure {
            echo '''
            ====================================
            PIPELINE FAILED
            Secret detected OR scanner/build error.
            Application deployment was stopped.
            ====================================
            '''
        }

        always {
            echo 'Jenkins pipeline execution completed.'
        }
    }
}

