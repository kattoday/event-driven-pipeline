🚀 Event-Driven AWS Pipeline

This project demonstrates a modular, event-driven architecture using AWS Lambda and Terraform. It automates cloud resource provisioning and integrates serverless compute with infrastructure-as-code best practices.

📦 Project Structure

`
event-driven-pipeline/
├── lambda/              # Source code for AWS Lambda function
├── lambda.zip           # Packaged Lambda deployment artifact (gitignored)
├── main.tf              # Terraform root module
├── outputs.tf           # Terraform output definitions
├── variables.tf         # Terraform input variables
├── terraform.tfstate    # Terraform state file (gitignored)
└── .gitignore           # Ensures clean version control
`

🛠️ Technologies Used

- AWS Lambda – Serverless compute triggered by cloud events
- Terraform – Infrastructure as Code for provisioning AWS resources
- CloudWatch (optional) – Logging and monitoring Lambda execution
- S3 (optional) – Event source or artifact storage

🚀 Getting Started

Prerequisites

- AWS CLI configured with appropriate IAM permissions
- Terraform installed (>= 1.0)
- Zip utility for packaging Lambda code

Setup Instructions

1. Clone the repo  
   `bash
   git clone https://github.com/your-username/event-driven-pipeline.git
   cd event-driven-pipeline
   `

2. Package the Lambda function  
   `bash
   cd lambda
   zip -r ../lambda.zip .
   `

3. Initialize Terraform  
   `bash
   terraform init
   `

4. Review and apply infrastructure  
   `bash
   terraform plan
   terraform apply
   `

📄 .gitignore Highlights

This repo excludes sensitive and auto-generated files:

- Terraform state and crash logs
- Lambda deployment zip
- Provider binaries (.terraform/)

✅ Status

✔️ Infrastructure provisioning tested  
✔️ Lambda packaging confirmed  
✔️ Git hygiene enforced via .gitignore

📚 Future Enhancements

- Add CloudWatch log group outputs
- Parameterize Lambda triggers via variables.tf
- Integrate S3 event source for Lambda

🧠 Author

Tammy — Resilient AWS builder focused on real-world cloud friendly automation.

---

Feel free to fork, adapt, and deploy your own event-driven workflows!
`
