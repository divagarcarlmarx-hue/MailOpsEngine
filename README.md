# MailOpsEngine

MailOpsEngine is a Python-based framework for collecting, processing, and managing emails with a rule engine.  
It uses Gmail API, Domain-Driven Design (DDD), and extensible conditions/actions to allow flexible email automation.

---

## 📌 Project Details
- **Name**: MailOpsEngine  
- **Type**: Rule-based email automation engine  
- **Email Provider**: Gmail (extensible for others)  
- **Tech**: Python, SQLite, Gmail API  

---

## ⚙️ Pre-requisites

### 1. Enable Gmail API & Create OAuth Client
1. Go to [Google Cloud Console](https://console.cloud.google.com/).  
2. Create a new project (or select an existing one).  
3. Navigate to **APIs & Services > Enabled APIs & services**.  
4. Click **Enable APIs and Services** → Search for **Gmail API** → Enable.  
5. Go to **APIs & Services > Credentials**.  
6. Click **Create Credentials > OAuth client ID**.  
   - Application type → **Desktop app**  
   - Download the **credentials.json** file.  
7. Place `credentials.json` into the `resources/` directory of this project.  

### 2. First-time Authentication
- When you run the CLI the first time, a browser will open for Gmail login.  
- After successful login, `token.json` will be generated in the `resources/` directory.  
- From next run onwards, Gmail API will use `token.json` for authentication.  

---

## 🚀 Functionalities  

- **Fetch Emails** from Gmail API and store them in SQLite  
- **Rules Engine** applies conditions on emails and executes actions  
- **Conditions Supported**:  
  - String: `Contains`, `Does Not Contain`, `Equals`, `Does Not Equal`  
  - Date: `Less Than`, `Greater Than` (days/months)  
- **Actions Supported**:  
  - `Mark as Read`  
  - `Mark as Unread`  
  - `Move Message` (system/custom labels)  

---

## 🔍 Conditions  

Conditions define the filters that emails must satisfy.  
Each condition has:  

- **Field** (From, To, Subject, Snippet, Received Date/Time)  
- **Predicate** (Contains, Equals, Less Than, etc.)  
- **Value**  
- **DataType** (String, Date, DateTime, Int)  

Example JSON:  

```json
{
  "predicate": "All",
  "conditions": [
    { "field": "From", "predicate": "contains", "value": "noreply@github.com", "type": "string" },
    { "field": "Received_Date", "predicate": "less_than", "value": "7", "type": "date" }
  ],
  "actions": ["mark_as_read", "move:Work"]
}
```

---

## ⚡ Actions  

Actions are executed when rules match.  
Current supported actions:  

- **Mark as Read** – Removes `UNREAD` label  
- **Mark as Unread** – Adds `UNREAD` label  
- **Move Message** – Removes `INBOX` and applies given label  

---

## 🛠️ Extending the System  

### ➕ Add a New Condition  

1. Implement a new condition class that extends `ConditionEvaluator`.  
2. Register it in `ConditionRegistry`.  

Example:  

```python
class StringStartsWithCondition(ConditionEvaluator):
    def evaluate(self, field_value: str, expected_value: str) -> bool:
        return field_value.startswith(expected_value)

ConditionRegistry.register("startswith", "string", StringStartsWithCondition)
```

---

### ➕ Add a New Action  

1. Implement a new action class that extends `ActionHandler`.  
2. Register it in `ActionRegistry`.  

Example:  

```python
class GmailStarMessageAction(ActionHandler):
    def execute(self, email, gmail_service) -> None:
        gmail_service.users().messages().modify(
            userId="me",
            id=email.id,
            body={"addLabelIds": ["STARRED"]}
        ).execute()

ActionRegistry.register("star", GmailStarMessageAction)
```

---

### ➕ Add a New Email Provider  

1. Create a new **Adapter** (e.g., `OutlookAdapter`) that converts raw provider DTOs → `EmailEntity`.  
2. Implement a new **Service** for fetching emails.  
3. Reuse the existing rules engine (no changes needed).  

---

## 📂 Project Structure  

```
MailOpsEngine/
│── service/
│   ├── domain/
│   │   ├── entity/       # EmailEntity, DTOs
│   │   ├── repository/   # EmailRepository interface
│   │   └── service/
│   ├       ├── collector/   # Collector implementation
│   ├       ├── processor/   # Processor implementation
│   ├── infrastructure/
│   │   ├── repository/   # SQLite implementation
│   │   └── registry/      # Registry implementation for Conditions and Actions
│   └── service/
│       └── processor/    # EmailProcessorService implementation
│       └── collector/    # EmailCollectorService implementation
│   └── interface/
│       └── processor    # Processor interface implementation
│       └── collector    # Collector interface implementation
│── resources/
│   ├── credentials.json
│── cli.py               # cli application entrypoint
│── README.md
```

# 🚀 How to Run MailOpsEngine

Follow these steps to build and run the MailOpsEngine CLI application.

---

## 1️⃣ Build the Executable
Run the provided build script:

```bash
pyinstaller --onefile service/cli.py --add-data "service/resources/*:resources"
```

## 2️⃣ Run the CLI Application
After building, you can run the executable directly:

```bash
/dist/cli <command>
```

## 3️⃣ Available Commands
- **Collect Emails** : Fetch emails from Gmail and store them in SQLite
    ```bash
    ./dist/cli collect
    ```
- **Process Emails** : Apply rules (from rules.json) to collected emails
    ```bash
    ./dist/cli process
    ```

## 4️⃣ First-Time Setup
- Ensure you have placed credentials.json inside the resources/ folder.
- On first run, the CLI will open a browser for Gmail authentication.
- A token.json file will be generated automatically in the same directory.

## 🤝 Contribution

Feel free to contribute!
- Add new Conditions or Actions
- Support additional email providers
- Improve rule evaluation or CLI features
- We welcome PRs and suggestions to make MailOpsEngine even more powerful.





