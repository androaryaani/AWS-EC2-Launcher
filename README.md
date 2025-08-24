# AWS EC2 Instance Manager - Streamlit App

## Kaise Run Kare (How to Run)

### 1. Dependencies Install Kare
```bash
pip install streamlit boto3
```

### 2. AWS Credentials Setup Kare
AWS credentials configure karne ke liye:
```bash
aws configure
```
Ya phir environment variables set kare:
```bash
set AWS_ACCESS_KEY_ID=your_access_key
set AWS_SECRET_ACCESS_KEY=your_secret_key
set AWS_DEFAULT_REGION=ap-southeast-1
```

### 3. Application Run Kare
```bash
streamlit run main.py
```

### 4. Browser Me Open Kare
http://localhost:8501 pe jaye

## AMI ID Problem Fix Karne Ke Liye

### Current AMI ID: `ami-0a3ece531caa5d49d`
Ye Singapore region (ap-southeast-1) ke liye hai.

### Different Regions Ke Liye AMI IDs:

**Singapore (ap-southeast-1):**
- Ubuntu 22.04: `ami-0a3ece531caa5d49d`
- Amazon Linux 2: `ami-0c02fb55956c7d316`

**US East (us-east-1):**
- Ubuntu 22.04: `ami-0c7217cdde317cfec`
- Amazon Linux 2: `ami-0c02fb55956c7d316`

**US West (us-west-2):**
- Ubuntu 22.04: `ami-0c2d3e23f757b5d84`
- Amazon Linux 2: `ami-0c02fb55956c7d316`

### AMI ID Change Kaise Kare:
1. Application me Settings page pe jaye
2. AMI ID field me correct AMI ID dale
3. Save Settings button pe click kare

## Permissions Problem Fix Karne Ke Liye

AWS IAM user ko ye permissions chahiye:
- `ec2:RunInstances`
- `ec2:TerminateInstances`
- `ec2:DescribeInstances`

### IAM Policy Example:
```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:RunInstances",
                "ec2:TerminateInstances",
                "ec2:DescribeInstances"
            ],
            "Resource": "*"
        }
    ]
}
```

## Features

1. **Launch Instance**: EC2 instance launch kare
2. **Delete Instances**: Saare instances terminate kare  
3. **Settings**: Region, instance type, aur AMI ID change kare

## Files

- `main.py` - Main Streamlit application
- `requirements.txt` - Dependencies
- `README.md` - Instructions