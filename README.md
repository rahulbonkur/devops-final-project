<div align="center">

<img src="https://capsule-render.vercel.app/api?type=waving&height=260&section=header&text=MULTI-APPLICATION%20DEVOPS&fontSize=34&fontColor=ffffff&fontAlignY=38&desc=CLOUD%20NATIVE%20%20%E2%80%A2%20%20CONTAINERS%20%20%E2%80%A2%20%20DELIVERY&descSize=14&descAlignY=58&animation=twinkling&color=0:050816,18:a78bfa,48:06b6d4,78:f472b6,100:090b1a&stroke=a78bfa&strokeWidth=2" width="100%" alt="MULTI-APPLICATION DEVOPS"/>

<img src="https://readme-typing-svg.demolab.com?font=JetBrains+Mono&weight=600&size=16&duration=2800&pause=900&color=a78bfa&center=true&vCenter=true&width=760&lines=CLOUD%20NATIVE%20%20%E2%80%A2%20%20CONTAINERS%20%20%E2%80%A2%20%20DELIVERY" alt="Animated project tagline"/>

[![GitHub](https://img.shields.io/badge/OPEN%20SOURCE-0B1020?style=for-the-badge&logo=github&logoColor=white)](https://github.com/rahulbonkur/devops-final-project) [![Profile](https://img.shields.io/badge/ENGINEER-RAHUL%20BONKUR-111827?style=for-the-badge&logo=github&logoColor=a78bfa)](https://github.com/rahulbonkur)

</div>

---

![AWS](https://img.shields.io/badge/Cloud-AWS-232F3E?logo=amazonaws&logoColor=white)
![Terraform](https://img.shields.io/badge/IaC-Terraform-7B42BC?logo=terraform&logoColor=white)
![Jenkins](https://img.shields.io/badge/CI%2FCD-Jenkins-D24939?logo=jenkins&logoColor=white)
![Ansible](https://img.shields.io/badge/Config-Ansible-EE0000?logo=ansible&logoColor=white)
![Docker](https://img.shields.io/badge/Containers-Docker-2496ED?logo=docker&logoColor=white)

A hands-on AWS project demonstrating two application delivery patterns: a containerised AI chatbot on ECS Fargate and a VM-based Flask recipe application deployed with Jenkins and Ansible. Infrastructure is provisioned using Terraform in AWS Mumbai (`ap-south-1`).

## Architecture

```mermaid
flowchart TB
  GH[GitHub] --> CB[CodeBuild]
  CB --> ECR[Amazon ECR]
  ECR --> ECS[ECS Fargate]
  ECS --> ALB[Application Load Balancer]
  ALB --> CHAT[AI Chatbot]
  GH --> J[Jenkins]
  J --> TF[Terraform]
  TF --> EC2[Recipe EC2]
  J --> AN[Ansible]
  AN --> EC2
  EC2 --> N[Nginx]
  N --> G[Gunicorn]
  G --> APP[Flask Recipe App]
```

## Application 1 — AI Chatbot

| Area | Implementation |
|---|---|
| Application | Python / Flask |
| Image build | Docker + AWS CodeBuild |
| Registry | Amazon ECR |
| Runtime | Amazon ECS Fargate |
| Traffic | Application Load Balancer |
| AI integration | Groq API |

**Flow:** GitHub push → CodeBuild image build → ECR push → ECS service update → Fargate task behind ALB.

## Application 2 — Recipe App

| Area | Implementation |
|---|---|
| Application | Python / Flask + SQLite |
| CI/CD | Jenkins |
| Infrastructure | Terraform / EC2 |
| Configuration | Ansible |
| App server | Gunicorn |
| Reverse proxy | Nginx |

**Flow:** GitHub push → Jenkins → Terraform provisioning → Ansible configuration and deployment → Nginx/Gunicorn application runtime.

## Explore the repository

<details>
<summary>Directory guide</summary>

- `app1-ai-chatbot/` — chatbot application, Dockerfile and build specification.
- `app2-recipe-app/` — Flask recipe application.
- `terraform/` — AWS infrastructure definitions.
- `jenkins/` — pipeline files.
- `ansible/` — configuration and deployment playbooks.
- `scripts/` — supporting automation.

</details>

## Engineering concepts

- Infrastructure as Code and repeatable provisioning.
- CI/CD for container and VM deployment models.
- Docker image build and registry workflow.
- Configuration management with Ansible.
- Separation of build, deployment and runtime responsibilities.
- IAM roles and secret injection patterns.

## Security checklist

- Keep API keys and credentials in a secrets manager or CI/CD credential store.
- Never commit real API keys, SSH private keys or populated secret files.
- Restrict SSH ingress to trusted IP ranges.
- Apply least-privilege IAM permissions.
- Review Terraform plans before applying changes.

> Demonstration project: verify current AWS resources, IAM policies, networking rules and secret configuration before live deployment.

See [ARCHITECTURE.md](./ARCHITECTURE.md) for additional design and deployment details.

---
Maintained by **Rahul Bonkur**.
