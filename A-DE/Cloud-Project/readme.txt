End-to-End ETL Pipeline on AWS

VM Server - EC2
Database - RDS
Storage - S3 bucket (folders) , objects (files)
Lambda - Trigger ETL
ETL
    Extract data
    Transform data
    Load into DW
    Generate Reports

AWS:
    S3 - Store files
    Lambda - Trigger ETL
    RDS - Store Processed Data
    Redshift -> Analytics
    Terraform -> Infrastructure Automation


Upload CSV
    AWS S3
        Lambda Trigger
            ETL Processing
                RDS PostgreSQL
                    Redshift
                        PowerBI

AWS - Free Account
Login AWS Console

Terraform Download : Run: terraform -version
Install AWS CLI
    aws --version

AWS Console 
    IAM
        Left Side Menu 
            Users
            Security Credentials
            Create Access Key

    Configure:
        Run: aws configure
            Access key
            secret key
            region
            output format - json

    Run: 
        aws s3 ls           

             








