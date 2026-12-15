# AWS Multi-Application DevOps Deployment

![AWS](https://img.shields.io/badge/Cloud-AWS-232F3E?logo=amazonaws&logoColor=white)
![Terraform](https://img.shields.io/badge/IaC-Terraform-7B42BC?logo=terraform&logoColor=white)
![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-D24939?logo=jenkins&logoColor=white)
![Ansible](https://img.shields.io/badge/Config-Ansible-EE0000?logo=ansible&logoColor=white)
![Docker](https://img.shields.io/badge/Containers-Docker-2496ED?logo=docker&logoColor=white)

A hands-on AWS project demonstrating two application delivery patterns in one infrastructure repository:

1. **AI Chatbot:** container build and deployment using AWS CodeBuild, Amazon ECR and Amazon ECS Fargate behind an Application Load Balancer.
2. **Recipe application:** VM-based deployment using Jenkins, Terraform and Ansible on Amazon Linux.

Infrastructure is provisioned using Terraform in the `ap-south-1` region.

## Architecture at a glance

```mermaid
flowchart TB
    GH[GitHub source] --> CB[AWS CodeBuild]
    CB --> ECR[Amazon ECR]
    ECR --> ECS[ECS Fargate service]
    ECS --> ALB[Application Load Balancer]
    ALB --> CHAT[AI Chatbot]

    GH --> J[Jenkins pipeline]
    J --> TF[Terraform]
    TF --> EC2[Recipe EC2 instance]
    J --> AN[Ansible playbook]
    AN --> EC2
    EC2 --> N[Nginx]
    N --> G[Gunicorn]
    G --> RECIPE[Flask Recipe App]
```

## Application 1 — AI Chatbot

| Area | Implementation |
|---|---|
| Application | Python / Flask |
| Container build | Docker |
| Build automation | AWS CodeBuild |
| Image registry | Amazon ECR |
| Runtime | Amazon ECS Fargate |
| Traffic entry | Application Load Balancer |
| AI integration | Groq API |

**Deployment flow**

1. Push application changes to GitHub.
2. CodeBuild builds and tags the container image.
3. The image is pushed to Amazon ECR.
4. The ECS service is updated to run the new image.
5. Fargate runs the task behind the load balancer.

## Application 2 — Recipe App

| Area | Implementation |
|---|---|
| Application | Python / Flask |
| Database | SQLite |
| CI/CD | Jenkins |
| Infrastructure | Terraform / EC2 |
| Configuration management | Ansible |
| Application server | Gunicorn |
| Reverse proxy | Nginx |

**Deployment flow**

1. Jenkins checks out the application source.
2. Terraform provisions the application EC2 instance.
3. Jenkins obtains the instance details from Terraform outputs.
4. Ansible installs dependencies and deploys the application.
5. Gunicorn runs the Flask app and Nginx exposes it over HTTP.

## Repository navigation

<details>
<summary>Application and infrastructure directories</summary>

- `app1-ai-chatbot/` — chatbot application, Dockerfile and build specification.
- `app2-recipe-app/` — Flask recipe application.
- `terraform/` — AWS infrastructure definitions.
- `jenkins/` — Jenkins pipeline files.
- `ansible/` — configuration and deployment playbooks.
- `scripts/` — supporting automation scripts.

</details>

## Key engineering concepts

- Infrastructure as Code and repeatable provisioning.
- CI/CD automation across container and VM deployment models.
- Docker image build and registry workflow.
- Configuration management with Ansible.
- Separation of build, deployment and runtime responsibilities.
- AWS IAM roles and secret injection patterns.

## Security checklist

- Store API keys and credentials in a secrets manager or CI/CD credential store.
- Never commit real API keys, SSH private keys, or populated secret files.
- Restrict SSH ingress to trusted IP ranges.
- Apply least-privilege IAM permissions.
- Review Terraform plans before applying changes.

> This is a demonstration project. Verify current AWS resources, IAM policies, networking rules and secret configuration before deploying it in a live environment.

## Further documentation

See [ARCHITECTURE.md](./ARCHITECTURE.md) for the detailed architecture and deployment flows.

---
Maintained by **Rahul Bonkur**.
