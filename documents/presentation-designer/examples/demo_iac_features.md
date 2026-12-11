# Test

## Slide 1. Infrastructure as Code (IaC)

```slide:title
+----------------------------------------------------------------+
| =Infrastructure as Code (IaC)                                  |
|                                                >>[Author Name] |
|                               >>Automation and Scripting, 2026 |
+----------------------------------------------------------------+
```

__Comment:__ Welcome to the lesson.

## Slide 2. Introduction to IaC

```slide:section
+----------------------------------------------------------------+
| =Introduction to IaC                                           |
| >>Managing infrastructure through code.                        |
+----------------------------------------------------------------+
```

__Comment:__ Intro section.

## Slide 3. What Is Infrastructure as Code?

```slide:content
+----------------------------------------------------------------+
| What Is Infrastructure as Code?                                |
|                                                                |
| IaC: managing infrastructure via machine-readable files        |
| - Replaces physical hardware setup and manual GUIs             |
| - Automates deployment, modification, and teardown             |
| Key role in DevOps and CI/CD                                   |
| - Fast response to changing business requirements              |
| - Identical environments for dev, test, and production         |
| Provisioning: creating VMs, networks, storage, and DBs automat |
+----------------------------------------------------------------+
```

__Comment:__ Definition.

## Slide 4. Declarative vs. Imperative Approach

```slide:two-columns
+----------------------------------------------------------------+
| Declarative vs. Imperative Approach                            |
|                                                                |
+-----------------------------+----------------------------------+
| Declarative Approach        | Imperative Approach              |
| - Describes desired end sta | - Specifies exact commands       |
| - System figures out how    | - Operator defines the order     |
| - Easier state tracking     | - Harder to maintain at scale    |
+-----------------------------+----------------------------------+
```

__Comment:__ Two approaches.

## Slide 5. Choosing an IaC Tool

```slide:content
+----------------------------------------------------------------+
| Choosing an IaC Tool                                           |
|                                                                |
| Criteria | Terraform | Ansible | CloudForm. | Puppet           |
| --- | --- | --- | --- | ---                                    |
| Task Type | Provision. | Config. | Provision. | Config.        |
| Cloud Support | Multi | Limited | AWS only | Limited           |
| Learning Curve | Medium | Low | Medium | High                  |
| State Mgmt | Yes | No | Yes | No                               |
| Agents | No | No | No | Yes                                    |
| Idempotency | Yes | Yes | Yes | Yes                            |
+----------------------------------------------------------------+
```

__Comment:__ Table.

## Slide 6. Ansible

```slide:section
+----------------------------------------------------------------+
| =Ansible                                                       |
| >>Simple, agentless configuration automation.                  |
+----------------------------------------------------------------+
```

__Comment:__ Ansible.

## Slide 7. Installing & Configuring Ansible

```slide:content
+----------------------------------------------------------------+
| Installing & Configuring Ansible                               |
|                                                                |
| Install (Ubuntu):                                              |
| $ sudo apt-get update && apt install ansible                   |
| Inventory (hosts.ini):                                         |
| ~~~ini                                                         |
| [webservers]                                                   |
| web1.example.com                                               |
| [dbservers]                                                    |
| db1.example.com                                                |
| ~~~                                                            |
| Config priority (first match wins, no merging):                |
| - ANSIBLE_CONFIG                                               |
| - ./ansible.cfg                                                |
+----------------------------------------------------------------+
```

__Comment:__ Install.

## Slide 8. Playbook Example: Web & DB Setup

```slide:content
+----------------------------------------------------------------+
| Playbook Example: Web & DB Setup                               |
|                                                                |
| playbook.yml:                                                  |
| ~~~yaml                                                        |
| - name: Install and start Apache on web servers                |
|   hosts: webservers                                            |
|   become: yes                                                  |
|   tasks:                                                       |
|     - name: Install Apache                                     |
|       apt: { name: apache2, state: present, update_cache: yes  |
|     - name: Start and enable Apache service                    |
|       service: { name: apache2, state: started, enabled: yes } |
| ~~~                                                            |
| Second play targets hosts: dbservers for mysql-server          |
+----------------------------------------------------------------+
```

__Comment:__ Playbook.

## Slide 9. Essential Ansible Modules

```slide:content
+----------------------------------------------------------------+
| Essential Ansible Modules                                      |
|                                                                |
| - `apt`: manage packages on Debian and Ubuntu systems          |
| - `yum`: manage packages on RedHat and CentOS systems          |
| - `service`: start, stop, restart, and enable system services  |
| - `copy`: transfer static files from control node to targets   |
| - `template`: render Jinja2 config templates with variables    |
| - `command`: run commands directly without a shell             |
| - `shell`: execute commands through a remote shell             |
| Prefer dedicated modules over command/shell for idempotency    |
+----------------------------------------------------------------+
```

__Comment:__ Modules.

## Slide 10. Performance, Remote State & Compliance

```slide:two-columns
+----------------------------------------------------------------+
| Performance, Remote State & Compliance                         |
|                                                                |
+-----------------------------+----------------------------------+
| Performance & Remote State  | Compliance & Policy as Code      |
| - Parallelism & split stack | - Define guardrails in code:     |
| - Remote backend: S3, Consu |   - Open Policy Agent (OPA)      |
| - Enable state locking      |   - Sentinel (Terraform Ent.)    |
| - Regular state backups     | - Automated compliance scans     |
|                             | - Reports for SOC2, PCI DSS      |
+-----------------------------+----------------------------------+
```

__Comment:__ Perf.

## Slide 11. Thank You

```slide:section
+----------------------------------------------------------------+
| =Thank You                                                     |
| >>Questions?                                                   |
+----------------------------------------------------------------+
```

__Comment:__ Thanks.

