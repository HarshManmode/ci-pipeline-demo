# CI Pipeline Demo — GitHub + Jenkins + Pytest

A minimal demonstration project showing how **Continuous Integration** works end-to-end: push code to GitHub → Jenkins automatically runs tests → build result is reported.

---

## 📁 Project Structure

```
DevOps 4/
├── app.py              # Simple Python utility functions
├── test_app.py         # Pytest test cases
├── requirements.txt    # Python dependencies
├── Jenkinsfile         # Declarative Jenkins pipeline
└── README.md           # This file
```

---

## 🛠 Tools Used

| Tool      | Purpose                                  |
|-----------|------------------------------------------|
| **Python**  | Application language                   |
| **pytest**  | Automated testing framework            |
| **Jenkins** | CI server that runs the pipeline       |
| **GitHub**  | Source code hosting & webhook triggers |

---

## 🚀 Running Tests Locally

```bash
# 1. Install dependencies
pip install -r requirements.txt

# 2. Run all tests
pytest --verbose
```

**Expected output:**

```
========================= test session starts ==========================
collected 14 items

test_app.py::TestAdd::test_add_positive_numbers        PASSED
test_app.py::TestAdd::test_add_negative_numbers         PASSED
test_app.py::TestAdd::test_add_zero                     PASSED
test_app.py::TestSubtract::test_subtract_positive       PASSED
test_app.py::TestSubtract::test_subtract_negative_result PASSED
test_app.py::TestMultiply::test_multiply_positive       PASSED
test_app.py::TestMultiply::test_multiply_by_zero        PASSED
test_app.py::TestReverseString::test_reverse_word       PASSED
test_app.py::TestReverseString::test_reverse_palindrome PASSED
test_app.py::TestReverseString::test_reverse_empty      PASSED
test_app.py::TestCapitalizeString::test_capitalize_lower PASSED
test_app.py::TestCapitalizeString::test_capitalize_already PASSED
test_app.py::TestCapitalizeString::test_capitalize_empty PASSED
========================= 14 passed in 0.05s ===========================
```

---

## ⚙️ Jenkins Setup

### 1. Install Required Jenkins Plugins

- **Git Plugin** — to clone the repository  
- **Pipeline Plugin** — to execute the `Jenkinsfile`  
- **JUnit Plugin** — to display test result reports  

### 2. Create a New Pipeline Job

1. Open Jenkins → **New Item** → enter a name (e.g. `ci-pipeline-demo`) → select **Pipeline** → OK.
2. Under **Pipeline → Definition**, choose **Pipeline script from SCM**.
3. Set **SCM** to **Git**.
4. Enter your **Repository URL** (e.g. `https://github.com/<your-username>/ci-pipeline-demo.git`).
5. Set **Branch Specifier** to `*/main`.
6. Set **Script Path** to `Jenkinsfile`.
7. Click **Save**.

### 3. Configure the GitHub Webhook

1. Go to your GitHub repository → **Settings** → **Webhooks** → **Add webhook**.
2. Set the **Payload URL** to:
   ```
   http://<your-jenkins-url>/github-webhook/
   ```
   > If Jenkins is running locally, use a tunnel service like **ngrok** to expose it:
   > ```bash
   > ngrok http 8080
   > ```
   > Then use the ngrok URL as the Payload URL.
3. Set **Content type** to `application/json`.
4. Choose **Just the push event**.
5. Click **Add webhook**.

### 4. Enable Webhook Trigger in Jenkins

1. Open your Jenkins pipeline job → **Configure**.
2. Under **Build Triggers**, check **GitHub hook trigger for GITScm polling**.
3. Save.

---

## 🔄 CI Pipeline Workflow

```
┌──────────────┐     ┌──────────────┐     ┌──────────────────────┐     ┌──────────────┐
│  Developer   │────▶│   GitHub     │────▶│   Jenkins Pipeline   │────▶│ Build Result │
│  git push    │     │  (webhook)   │     │                      │     │              │
└──────────────┘     └──────────────┘     │ 1. Clone Repo        │     │  ✅ PASS     │
                                          │ 2. Install Deps      │     │  ❌ FAIL     │
                                          │ 3. Run pytest        │     │              │
                                          └──────────────────────┘     └──────────────┘
```

**Step-by-step:**

1. **Developer pushes code** to the GitHub repository (`git push origin main`).
2. **GitHub fires a webhook** → sends a POST request to the Jenkins server.
3. **Jenkins receives the webhook** and starts the pipeline job.
4. **Stage 1 — Clone**: Jenkins checks out the latest code from the repository.
5. **Stage 2 — Install**: Jenkins creates a Python virtual environment and installs `pytest`.
6. **Stage 3 — Test**: Jenkins runs `pytest --verbose` and generates a JUnit XML report.
7. **Post-build**: Jenkins archives the test report and prints the build result (SUCCESS or FAILURE).

---

## 📋 Expected Jenkins Console Output

### ✅ Successful Build

```
Started by GitHub push by <username>
[Pipeline] stage (Clone Repository)
[Pipeline] checkout scm
 > git checkout main
[Pipeline] stage (Install Dependencies)
 > python3 -m venv venv
 > pip install -r requirements.txt
Successfully installed pytest-9.0.2
[Pipeline] stage (Run Tests)
 > pytest --verbose --junitxml=reports/results.xml
========================= test session starts ==========================
collected 14 items
test_app.py::TestAdd::test_add_positive_numbers          PASSED
test_app.py::TestAdd::test_add_negative_numbers          PASSED
...
========================= 14 passed in 0.05s ===========================
======================================
  Build Result: SUCCESS
======================================
✅ All tests passed! Build is GREEN.
Finished: SUCCESS
```

### ❌ Failed Build (if a test fails)

```
[Pipeline] stage (Run Tests)
 > pytest --verbose --junitxml=reports/results.xml
========================= test session starts ==========================
test_app.py::TestAdd::test_add_positive_numbers          FAILED
...
========================= 1 failed, 13 passed in 0.06s ================
======================================
  Build Result: FAILURE
======================================
❌ Some tests failed. Build is RED.
Finished: FAILURE
```

---

## 📝 License

This project is for educational / demonstration purposes only.
