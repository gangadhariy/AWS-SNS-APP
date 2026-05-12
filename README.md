# AWS SNS Subscription App (Docker + Flask + IAM Role)

A containerized Python Flask application that demonstrates how **Amazon SNS** works using:

- **AWS SNS Topic**
- **Email Subscription Confirmation**
- **IAM Role Authentication**
- **Dockerized Flask App**
- **Health API**
- **Signup UI**
- **Automatic Subscription Flow**

---

# Architecture

User → Flask App → AWS SNS Topic → Confirmation Email → User Confirms → Subscriber Active

---

# Features

- Beautiful SNS landing page
- Email signup form
- SNS email subscription confirmation
- Health endpoint
- Dockerized deployment
- IAM Role-based authentication
- No hardcoded AWS credentials

---

# Prerequisites

- AWS Account
- EC2 Ubuntu Instance
- Docker installed
- SNS Topic created
- IAM Role with SNS permissions

---

# Step 1: Create SNS Topic

AWS Console → SNS → Topics → Create topic

Type:

```text
Standard
```

Name:

```text
sns-learner-topic
```

Copy Topic ARN:

```text
arn:aws:sns:ap-south-1:ACCOUNT_ID:sns-learner-topic
```

---

# Step 2: Create IAM Role

AWS Console → IAM → Roles → Create Role

Trusted Entity:

```text
AWS Service
```

Use Case:

```text
EC2
```

Attach Permission:

```text
AmazonSNSFullAccess
```

Role Name:

```text
MY-EC2toSNS
```

Create role.

---

# Step 3: Attach Role to EC2

EC2 → Instance → Actions → Security → Modify IAM Role

Select:

```text
MY-EC2toSNS
```

Save.

Wait 1–2 minutes.

Verify:

```bash
TOKEN=$(curl -X PUT \
"http://169.254.169.254/latest/api/token" \
-H "X-aws-ec2-metadata-token-ttl-seconds: 21600")

curl -H "X-aws-ec2-metadata-token:$TOKEN" \
http://169.254.169.254/latest/meta-data/iam/security-credentials/
```

Expected:

```text
MY-EC2toSNS
```

---

# Step 4: Install Docker

```bash
sudo apt update
sudo apt install docker.io -y
sudo systemctl enable docker
sudo systemctl start docker
```

Verify:

```bash
docker --version
```

---

# Step 5: Project Structure

```text
sns-app/
 ├── main.py
 ├── Dockerfile
 ├── requirements.txt
 └── README.md
```

---

# Step 6: requirements.txt

```txt
flask
boto3
gunicorn
```

---

# Step 7: Dockerfile

```dockerfile
FROM python:3.12-slim

WORKDIR /app

COPY requirements.txt .

RUN pip install --no-cache-dir -r requirements.txt

COPY main.py .

EXPOSE 5000

CMD ["gunicorn","-b","0.0.0.0:5000","main:app"]
```

---

# Step 8: Build Docker Image

```bash
sudo docker build -t sns-app .
```

---

# Step 9: Run Container

Replace with your Topic ARN:

```bash
sudo docker run -d \
-p 5000:5000 \
-e AWS_REGION=ap-south-1 \
-e TOPIC_ARN=YOUR_TOPIC_ARN \
--name sns-container \
sns-app
```

No access keys needed because EC2 IAM Role is used automatically.

---

# Step 10: Configure EC2 Security Group

Inbound Rules:

| Type | Port | Source |
|------|------|--------|
| SSH | 22 | 0.0.0.0/0 |
| HTTP | 80 | 0.0.0.0/0 |
| Custom TCP | 5000 | 0.0.0.0/0 |

Save.

---

# Step 11: Access Application

Get Public IP:

```bash
curl ifconfig.me
```

Open browser:

```text
http://YOUR_PUBLIC_IP:5000
```

---

# Step 12: Test SNS Flow

Enter email → Subscribe

You receive:

```text
AWS Notification - Subscription Confirmation
```

Click:

```text
Confirm subscription
```

Subscription becomes active.

---

# Health Endpoint

```text
http://YOUR_PUBLIC_IP:5000/health
```

Response:

```json
{
  "status": "healthy"
}
```

---

# View Logs

```bash
sudo docker logs -f sns-container
```

---

# Restart Container

```bash
sudo docker restart sns-container
```

---

# Stop Container

```bash
sudo docker stop sns-container
```

---

# Remove Container

```bash
sudo docker rm sns-container
```

---

# Learning Outcomes

This project demonstrates:

- AWS SNS
- IAM Roles
- EC2 Metadata Service (IMDSv2)
- Docker Containerization
- Flask API Development
- Environment Variables
- Email Subscription Workflow
- Production-style AWS Authentication

---

# Author

Built by Learner for understanding AWS SNS internals.
