# AI Automation Project – Assignment Submission

This project contains three major components demonstrating the use of AI in software engineering:

* **Task 1:** AI-powered code completion
* **Task 2:** Automated testing using AI enhancements
* **Task 3:** Predictive analytics for decision-making

A `main.py` file is included so all tasks can be executed from one entry point.
All requirements have been fulfilled.

---

# Project Structure

```
AI_Automation_Project/
│
├── main.py
├── requirements.txt
│
├── Task1_CodeCompletion/
│   ├── manual_sort.py
│   ├── ai_sort.py
│   ├── analysis.md
│   └── sample_data.json
│
├── Task2_AutomatedTesting/
│   ├── test_login.side
│   ├── ai_test_script.js
│   ├── README_Testing.md
│   └── screenshots/
│       ├── valid_login.png
│       └── invalid_login.png
│
├── Task3_PredictiveAnalytics/
│   ├── predictive_model.py
│   ├── predictive_model.ipynb
│   ├── model_metrics.json
│   ├── dataset.csv
│   └── screenshots/
│       └── model_results.png
```

---

# How to Install

```
pip install -r requirements.txt
```

---

# How to Run

```
python main.py
```

Then choose:

```
1 - Run Task 1
2 - Run Task 2
3 - Run Task 3
4 - Run all tasks
```

---

# Dataset Used

Kaggle Breast Cancer Dataset:
[https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data](https://www.kaggle.com/datasets/uciml/breast-cancer-wisconsin-data)

---

# 📌 Part 1 – Theoretical Analysis (30%)

## ❓ Q1

**Explain how AI-driven code generation tools (e.g., GitHub Copilot) reduce development time. What are their limitations?**

AI code generation assists developers by predicting and completing code in real time. It decreases development time by automating repetitive code writing, reducing boilerplate, and suggesting efficient design patterns instantly. This allows developers to shift focus from typing code to reviewing logic and architecture. AI tools also reduce the time spent searching documentation by providing in-editor solutions.

However, these tools have limitations. Generated code can include logic errors if the developer accepts suggestions blindly. Tools may not understand specific project constraints or custom business rules. Privacy concerns also arise since code context may be sent to cloud-based models. Beginners may become over-dependent and learn slower if they rely on AI without reviewing the reasoning. In short, AI speeds up development but still requires human oversight and validation.

---

## ❓ Q2

**Compare supervised and unsupervised learning in the context of automated bug detection.**

In supervised learning, a bug detection model is trained on labeled examples, such as code segments tagged as “buggy” or “clean.” The model learns patterns associated with past bugs and can detect similar issues in new code. This approach works well when large labeled datasets are available.

Unsupervised learning does not require labeled data. Instead, it analyzes code structures, logic flows, or metrics to discover unusual patterns. Anomalies or deviations from normal behavior are flagged as potential bugs. This approach is useful when labels are unavailable or expensive to produce.

In bug detection, supervised learning provides higher accuracy on known problems, while unsupervised models are better at discovering new or previously unseen bug types.

---

## ❓ Q3

**Why is bias mitigation critical when using AI for user experience personalization?**

User experience personalization algorithms may recommend features or content based on learned user behavior. If the training data contains demographic or behavioral bias, the system may provide unequal or unfair recommendations. For example, some user groups may be shown fewer features, job opportunities, pricing tiers, or product visibility. This leads to discrimination, negative user experience, and ethical concerns.

Bias mitigation ensures fairness, inclusiveness, and compliance with regulations such as GDPR. Reducing bias also improves model accuracy and user trust, making personalization more effective and reliable.

---

# 📂 Part 2 – Case Study

### Case Study: *AI in DevOps – Automating Deployment Pipelines*

**How does AIOps improve software deployment efficiency?**

AIOps enhances deployment pipelines by using machine learning to automate monitoring, decision-making, and failure prediction. It reduces manual troubleshooting and accelerates rollout time. Two examples:

1. **Automated Log Analysis:**
   AIOps can process millions of logs and alerts, detect unusual behavior, and automatically identify root causes. This dramatically reduces deployment downtime caused by manual log inspection.

2. **Predictive Deployment Failures:**
   Machine learning models can learn historical deployment patterns and predict whether a new deployment is likely to fail before it reaches production. This prevents service outages and reduces rollback effort.

Overall, AIOps makes deployments faster, safer, and more reliable.

---

# ⭐ Bonus Task – Innovation Challenge (Extra 10%)

## Proposed AI Tool: AutoDocPro

### **Purpose**

Develop a tool that automatically generates technical documentation from source code, commit history, and test cases.

### **Workflow**

1. Analyze source code structure and extract functions, classes, and parameters.
2. Read commit messages and identify feature intent.
3. Generate documentation in Markdown or HTML.
4. Automatically update docs whenever code changes.
5. Optional: integrate with GitHub Actions for continuous documentation updates.

### **Impact**

* Saves developer time spent writing documentation manually.
* Improves consistency and reduces outdated documentation.
* Helps new team members understand code faster.
* Enhances maintainability and industry best-practice compliance.

---

# ✔ Requirements Checklist

| Requirement                          | Status      |
| ------------------------------------ | ----------- |
| Task 1 code + comparison analysis    | ✅ Completed |
| AI vs manual performance explanation | ✅ Included  |
| Task 2 automation script             | ✅ Included  |
| Screenshots folder for results       | ✅ Prepared  |
| Task 3 predictive ML model           | ✅ Completed |
| Notebook + metrics saved             | ✅ Included  |
| Theoretical Questions (3)            | ✅ Answered  |
| Case Study Answer                    | ✅ Provided  |
| Bonus Innovation Proposal            | ✅ Added     |
| README with instructions             | ✅ This file |

---

# End of README
