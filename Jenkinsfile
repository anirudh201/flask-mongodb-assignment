pipeline {
  agent any

  stages {
    stage('Pull Code') {
      steps {
        git 'https://github.com/anirudh201/flask-mongodb-assignment.git'
      }
    }

    stage('Install Dependencies') {
      steps {
        sh 'pip3 install -r requirements.txt'
      }
    }

    stage('Restart Flask') {
      steps {
        sh 'sudo -u ubuntu pm2 restart flask || sudo -u ubuntu pm2 start app.py --name flask --interpreter python3'
      }
    }
  }
}
