pipeline{
  agent any
  
    stages{
      stage('Checkout'){
        steps{
          checkout scm
        }
      }
      
      stage('Build'){
        steps{
          echo 'Checking Python application'
          bat 'C:\\Users\\Ganesha\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
        }
      }
      
      stage('Test'){
        steps{
          echo 'Executing automated tests'
          bat 'C:\\Users\\Ganesha\\AppData\\Local\\Programs\\Python\\Python314\\python.exe
        }
      }
      
      stage('Run Application'){
        steps{
          bat 'C:\\Users\\Ganesha\\AppData\\Local\\Programs\\Python\\Python314\\python.exe'
        }
      }
    }
    post{
      success{
        echo 'CI pipeline completed successfully'
      }
      failure{
        echo 'CI pipeline failed'
      }
    }
  }

