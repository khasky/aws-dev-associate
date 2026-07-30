# Deployment, CI/CD & release engineering

## Git to production: what the exam asks about

You need a clear picture of **how code gets from Git to production**: build, test, deploy, and **rollback** when something breaks.

---

## AWS CodePipeline

**Orchestrator:** **Source** → **Build** → **Deploy** (and optional manual approval).

**Sources:** CodeCommit, GitHub (via CodeStar Connections), S3, Bitbucket.

**Artifacts:** Pass **output** of one stage as **input** to the next (often via S3 artifact bucket).

---

## AWS CodeBuild

**Fully managed build service.** You define **`buildspec.yml`** in repo root or inline.

Typical phases: `install`, `pre_build`, `build`, `post_build`.

**Environment:** Managed images (Amazon Linux, Ubuntu, Windows) or custom Docker images.

See [examples/buildspec.yml](../examples/buildspec.yml).

---

## AWS CodeDeploy

Deploys to **EC2**, **on-premises**, **Lambda**, **ECS**.

### EC2 / on-premises

- **In-place:** update existing instances.
- **Blue/Green:** new **Auto Scaling** group or new instances behind load balancer; traffic shift when healthy.

### Lambda

Traffic shifting: **Canary**, **Linear**, **All-at-once**. Works with Lambda **aliases** and **weighted** routing between versions.

### ECS

**Blue/Green** via **Application Load Balancer** target groups; CodeDeploy manages **task sets**.

---

## Infrastructure as Code

### AWS CloudFormation

**Declarative** templates (YAML/JSON); **stack** is the unit of create/update/delete.

**Drift detection:** template vs actual resources.

**Change sets:** preview before apply.

### AWS CDK

Define infrastructure in **TypeScript, Python, Java, C#, Go**; **synthesizes** CloudFormation.

**Developer benefit:** reuse, tests, higher-level constructs (`aws-cdk-lib`).

### AWS SAM

**Serverless-focused** extension of CloudFormation; **`AWS::Serverless::*`** transforms; local **`sam local invoke`** / **`sam local start-api`**.

See [examples/template-sam.yaml](../examples/template-sam.yaml).

---

## Elastic Beanstalk deployment policies (quick reference)

- **All at once:** fastest, **downtime** risk.
- **Rolling:** batch by batch; reduced capacity during deploy.
- **Rolling with additional batch:** maintains capacity.
- **Immutable:** new **temporary** ASG; safest for many stateless apps.

---

## Next

- [Security for developers](07-security-for-developers.md)
