# AWS EC2 Inventory Automation

## Project Overview

AWS EC2 Inventory Automation is a Python-based automation tool that uses Boto3 to retrieve information about EC2 instances in an AWS region.

The application processes the retrieved data, displays an organized inventory in the terminal, and generates JSON and CSV reports.

The project demonstrates practical Python programming, AWS SDK integration, error handling, logging, configuration management, and modular programming.

## Features

- Retrieve EC2 instance information using Boto3.
- Handle paginated AWS API responses.
- Extract important instance details:
  - Instance ID
  - Instance Name
  - Instance Type
  - Instance State
  - Private IP Address
  - Availability Zone
- Display EC2 inventory in a formatted terminal table.
- Export inventory into JSON and CSV formats.
- Handle AWS API and Boto3 exceptions.
- Maintain application logs.
- Manage project directories using pathlib.
- Configure AWS region using environment variables and `.env`.
- Organize application code into separate Python modules.

## Technologies Used

- Python
- AWS EC2
- Boto3
- python-dotenv
- JSON
- CSV
- pathlib
- Python Logging




## Project Structure

```text
Python_folder/
│
├── main.py
├── config.py
├── ec2.py
├── inventory.py
├── export.py
│
├── .env
├── .gitignore
├── requirements.txt
├── README.md
│
├── reports/
│   ├── inventory.json
│   └── output.csv
│
└── logs/
    └── inventory.log
```

### Module Responsibilities

| File | Description |
|---|---|
| `main.py` | Application entry point and execution flow |
| `config.py` | AWS region, environment variables, directory paths, and logging configuration |
| `ec2.py` | AWS EC2 client creation and instance retrieval |
| `inventory.py` | Instance data extraction and terminal display |
| `export.py` | JSON and CSV report generation |
| `.env` | External configuration |
| `requirements.txt` | Python dependencies |
| `.gitignore` | Excludes sensitive and unnecessary files |

## AWS IAM Permissions

The application requires permission to describe EC2 instances.

Attach an IAM policy with the following permission to the IAM identity used by Boto3:

```json
{
    "Version": "2012-10-17",
    "Statement": [
        {
            "Effect": "Allow",
            "Action": [
                "ec2:DescribeInstances"
            ],
            "Resource": "*"
        }
    ]
}
```

For EC2-hosted execution, an IAM role attached to the EC2 instance can provide these permissions without hardcoding AWS credentials.

## Installation and Setup

### 1. Clone the repository

```bash
git clone <YOUR_GITHUB_REPOSITORY_URL>
cd <YOUR_PROJECT_DIRECTORY>
```

### 2. Create a virtual environment

```bash
python3 -m venv .venv
```

Activate it on macOS/Linux:

```bash
source .venv/bin/activate
```

### 3. Install dependencies

```bash
pip install -r requirements.txt
```

### 4. Configure AWS authentication

Configure AWS credentials using an appropriate AWS credential provider.

For EC2-hosted execution, attach an IAM role with the required permissions.

Do not hardcode AWS access keys or secret keys in the application.

### 5. Configure the AWS region

Create a `.env` file in the project root:

```text
AWS_REGION_NAME=ap-south-1
```

Change the region as required.

## Running the Application

Execute the application from the project root:

```bash
python3 main.py
```

The application will:

1. Connect to AWS EC2.
2. Retrieve instance information using pagination.
3. Extract relevant instance details.
4. Display the inventory in the terminal.
5. Generate JSON and CSV reports.
6. Record execution details in the log file.

## Generated Reports

The application generates:

- `reports/inventory.json` — EC2 inventory in JSON format.
- `reports/output.csv` — EC2 inventory in CSV format.
- `logs/inventory.log` — Application execution logs.

## Error Handling

The application handles AWS-related exceptions, including:

- `ClientError`
- `BotoCoreError`

It also distinguishes between a successful request returning no instances and a failed AWS API request.

## Future Improvements

- Add automated unit testing with pytest.
- Support filtering by instance state, tags, and instance type.
- Add command-line arguments for AWS region selection.
- Add additional inventory export formats.
- Integrate automated execution through CI/CD.

## Author

Raj Sharma

GitHub: <YOUR_GITHUB_PROFILE_URL>


## Sample Execution

Run the application:

```bash
python3 main.py
```

### Sample Terminal Output

```text
--------------------------------------------------------------------------------------------------------------
INSTANCE ID         NAME                 TYPE              STATE         PRIVATE IP        AZ
--------------------------------------------------------------------------------------------------------------
i-0123456789abcdef0 web-server-01        t2.micro          running       172.31.10.25      ap-south-1a
i-0123456789abcdef1 database-server      t2.medium         stopped       N/A               ap-south-1b
--------------------------------------------------------------------------------------------------------------
```

*Note: The output above is illustrative. Actual inventory depends on the EC2 instances in the configured AWS region.*

### Sample JSON Output

```json
[
    {
        "Instance ID": "i-0123456789abcdef0",
        "Name": "web-server-01",
        "Type": "t2.micro",
        "State": "running",
        "Private IP": "172.31.10.25",
        "AZ": "ap-south-1a"
    }
]
```

### Sample CSV Output

```csv
Instance ID,Name,Type,State,Private IP,AZ
i-0123456789abcdef0,web-server-01,t2.micro,running,172.31.10.25,ap-south-1a
```

---

## Learning Outcomes

Through this project, I gained practical experience with:

- Integrating Python applications with AWS services using Boto3.
- Retrieving and processing AWS API responses.
- Implementing pagination for large API responses.
- Working with Python dictionaries, lists, functions, and modules.
- Handling exceptions and implementing application logging.
- Managing files and directories using pathlib.
- Separating application configuration from business logic.
- Generating structured reports using JSON and CSV.
- Organizing Python applications using modular programming.