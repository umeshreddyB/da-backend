#!/usr/bin/env python3
"""Generate the 24-week / 144-day study plan and skill-system catalog."""

import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[2]
BACKEND_DAYS = Path(__file__).resolve().parent / "dsDays.json"
FRONTEND_DAYS = ROOT / "data-science-study" / "src" / "data" / "dsDays.json"
SKILL_HTML = ROOT / "data-science-study" / "public" / "skill-system.html"
SKILL_DATA_JSON = Path(__file__).resolve().parent / "skillCatalog.json"

PHASES = [
    (1, "Mathematical foundations", "Mathematics and first ML model"),
    (2, "Statistics and supervised ML", "Statistics, tests, and classifiers"),
    (3, "Advanced ML and evaluation", "Ensembles, features, and project completion"),
    (4, "Deep learning and Generative AI", "Neural networks, LLMs, and RAG"),
    (5, "Azure and MLOps", "Cloud, training, deployment, and monitoring"),
    (6, "Databricks, portfolio and placements", "Spark, MLflow, projects, and interviews"),
]

# Each week: title, 6 day tuples (topic, focus, extra tasks)
WEEKS = [
    {
        "title": "Algebra, functions and mathematical intuition",
        "days": [
            (
                "Prerequisite assessment and algebra",
                "Complete the mathematics assessment, then revise variables, equations, inequalities, and absolute values.",
                [
                    "0–30 min: answer the 10 prerequisite questions without notes and explain each result.",
                    "30–45 min: mark weak concepts and prepare the Python environment.",
                    "45–65 min: revise functions, slope, and intercept.",
                    "65–80 min: implement a simple linear function and plot its graph.",
                    "80–90 min: explain the concept without notes and record doubts.",
                ],
            ),
            (
                "Functions and equations",
                "Inputs, outputs, domain, range, linear and quadratic functions, and rearranging equations.",
                [
                    "Write f(x) = 2x + 3 and evaluate it for three inputs by hand.",
                    "Rearrange a linear equation and a quadratic expression, then check with Python.",
                ],
            ),
            (
                "Graphs, slope and intercept",
                "Cartesian coordinates, equation of a straight line, positive and negative slopes.",
                [
                    "Plot y = 2x + 3 and y = -x + 5, then describe what the slope and intercept do.",
                    "Change the slope and intercept and record how predictions change.",
                ],
            ),
            (
                "Exponents, logarithms and SQL",
                "Powers, exponential and logarithmic functions, natural log, and SQL SELECT, WHERE, ORDER BY, DISTINCT, NULL, COUNT, SUM, AVG, GROUP BY.",
                [
                    "Calculate log2(8) and explain why logarithms are used.",
                    "Write SQL queries for SELECT, WHERE, GROUP BY, COUNT, SUM, and AVG.",
                ],
            ),
            (
                "Summation, averages and Python implementation",
                "Summation notation, product notation, arithmetic mean, weighted average, and turning an equation into a Python function.",
                [
                    "Compute a mean and a weighted average by hand, then with a Python loop.",
                    "Turn y = wx + b into a Python function and test it on sample study hours.",
                ],
            ),
            (
                "Practical exercise and revision",
                "Create a study-hours and marks dataset, plot lines, change slope and intercept, and calculate average marks.",
                [
                    "Build the small study-hours dataset, plot it, and draw at least three straight lines.",
                    "Answer: what happens when slope increases, what the intercept represents, and how an equation becomes a Python function.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Linear algebra",
        "days": [
            (
                "Scalars and vectors",
                "Scalars, vectors, row and column vectors, dimensions, addition, subtraction, and scalar multiplication.",
                ["Add and scale two vectors by hand, then confirm with NumPy."],
            ),
            (
                "Vector operations and magnitude",
                "Vector magnitude, unit vectors, and geometric intuition for length.",
                ["Compute the magnitude of [3, 4] by hand and write a Python loop for it."],
            ),
            (
                "Dot product and weighted predictions",
                "Element-wise products, weighted combinations, and the ML use of the dot product.",
                ["Calculate [2, 3, 4] · [5, 2, 1] manually and explain the result as a weighted prediction."],
            ),
            (
                "Matrices, dimensions and SQL joins",
                "Matrix shape, identity, addition, transpose, multiplication rules, INNER JOIN, LEFT JOIN, keys, and aggregation after joins.",
                [
                    "Decide whether a 3×2 matrix can multiply a 2×4 matrix and state the output shape.",
                    "Write INNER JOIN and LEFT JOIN queries and check for duplicated rows.",
                ],
            ),
            (
                "Matrix multiplication using NumPy",
                "Nested-loop matrix multiplication, then the same calculation with NumPy.",
                ["Implement matrix multiplication with nested loops, then compare with NumPy."],
            ),
            (
                "Practical implementation and assessment",
                "Represent 100 students and 3 features as X(100×3), weights as W(3×1), and compute XW.",
                [
                    "Build the 100×3 feature matrix and 3×1 weight vector, then explain why XW gives 100 predictions.",
                    "Checkpoint: calculate a dot product, identify valid multiplications, and explain why ML uses matrices.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Probability from fundamentals",
        "days": [
            (
                "Sample space, events and probability rules",
                "Random experiments, outcomes, sample space, events, complements, and basic probability rules.",
                ["List the sample space for two coin tosses and compute P(two heads)."],
            ),
            (
                "Union, intersection and counting",
                "Union, intersection, factorials, permutations, and combinations.",
                ["Solve two counting problems using combinations before using a formula sheet."],
            ),
            (
                "Independent and dependent events",
                "Mutually exclusive, independent, and dependent events, addition rule, and multiplication rule.",
                ["Classify three event pairs as independent or dependent and justify each."],
            ),
            (
                "Conditional probability and SQL",
                "P(A|B), changing the denominator, plus SQL CASE WHEN, HAVING, COUNT DISTINCT, and percentages.",
                [
                    "From the study/pass table, compute P(Passed|Studied) and P(Studied|Passed).",
                    "Write a SQL query that calculates a conditional percentage with CASE WHEN.",
                ],
            ),
            (
                "Bayes' theorem",
                "Prior, likelihood, evidence, posterior, and base rate.",
                ["Solve one Bayes problem with a table first, then with the formula."],
            ),
            (
                "Probability simulations and revision",
                "Simulate coin tosses and dice rolls, compare experimental and theoretical probabilities, and implement Bayes.",
                [
                    "Simulate 10,000 coin tosses and dice rolls in Python.",
                    "Independently solve at least 10 basic, 5 conditional, and 3 Bayes questions.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Calculus, gradient descent and linear regression",
        "days": [
            (
                "ML fundamentals and linear regression",
                "AI vs ML vs deep learning, supervised learning, features, labels, parameters, weights, bias, and predictions.",
                ["For the study-hours table, write ŷ = wx + b and predict marks at 5 hours."],
            ),
            (
                "Residuals and loss functions",
                "Residuals, absolute error, squared error, MAE, MSE, and RMSE.",
                ["Compute MAE and MSE by hand for four predictions, including the MSE formula."],
            ),
            (
                "Derivatives and partial derivatives",
                "Rate of change, derivatives, power rule, product rule, chain rule, partial derivatives, and gradients.",
                ["Differentiate x^2 + 3x + 2 and (w-3)^2, showing the chain rule steps."],
            ),
            (
                "Gradient descent manual calculations",
                "Cost, initial weights, gradients, learning rate, iterations, and convergence.",
                [
                    "Trace L(w) = (w-3)^2 from w = 1 with learning rate 0.1 for at least four updates.",
                    "Explain why the weight moves towards 3 and why the loss decreases.",
                ],
            ),
            (
                "Linear regression from scratch",
                "Implement prediction, MSE, and weight updates in Python or NumPy without scikit-learn.",
                ["Write the training loop yourself, then print weights after several iterations."],
            ),
            (
                "Scikit-learn implementation and evaluation",
                "Mini-project 1: student marks predictor with baseline, manual regression, sklearn, MAE, MSE, and RMSE.",
                [
                    "Load data, split train/test, create a mean baseline, train LinearRegression, and compare metrics.",
                    "Month 1 check: explain gradient descent and weight updates without notes.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Descriptive statistics and probability distributions",
        "days": [
            (
                "Data types, mean, median and mode",
                "Numerical, categorical, discrete, continuous, nominal, ordinal data, and central tendency.",
                ["Compute mean, median, and mode by hand, including a case with an outlier."],
            ),
            (
                "Variance, standard deviation and percentiles",
                "Range, population and sample variance, standard deviation, quartiles, IQR, and z-score.",
                ["Calculate variance and standard deviation with Python loops, not a library shortcut."],
            ),
            (
                "Random variables and expected value",
                "Discrete and continuous random variables, expected value, PMF, PDF, and CDF.",
                ["Compute expected value for a small discrete distribution by hand."],
            ),
            (
                "Probability distributions and SQL",
                "Bernoulli, binomial, uniform, normal, Poisson, skewness, plus SQL subqueries, CTEs, and nested aggregation.",
                [
                    "Sketch a normal distribution and mark mean and standard deviation.",
                    "Write a CTE and a subquery that filter on an aggregate.",
                ],
            ),
            (
                "Correlation and data exploration",
                "Covariance, Pearson correlation, correlation versus causation, and sampling bias.",
                ["Compute a correlation on a small table and write why it is not causation."],
            ),
            (
                "Mini-project and revision",
                "Mini-project 2: exploratory data analysis on a public customer or student dataset.",
                [
                    "Inspect missing values, duplicates, summary statistics, outliers, distributions, and correlations.",
                    "Write five meaningful observations, including why a company mean salary can mislead.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Inferential statistics and hypothesis testing",
        "days": [
            (
                "Population, sampling and bias",
                "Population, sample, random and stratified sampling, sampling bias, and sampling distributions.",
                ["Give one example of sampling bias and how you would reduce it."],
            ),
            (
                "Standard error, CLT and confidence intervals",
                "Parameters vs statistics, standard error, central limit theorem, confidence intervals, and margin of error.",
                ["Interpret a confidence interval in plain English without saying the parameter is random."],
            ),
            (
                "Hypothesis testing and p-values",
                "Null and alternative hypotheses, significance level, p-value, Type I/II errors, and power intuition.",
                ["State H0 and H1 for a conversion-rate comparison and explain what a p-value is not."],
            ),
            (
                "Statistical tests and SQL window functions",
                "When to use z-test, t-test, chi-square, two-proportion test, and ANOVA overview; SQL window functions.",
                [
                    "Match four business questions to the correct statistical test.",
                    "Write ROW_NUMBER, RANK, DENSE_RANK, LEAD, LAG, and a running total.",
                ],
            ),
            (
                "A/B testing implementation",
                "Control, treatment, random assignment, conversion rate, lift, effect size, and sample size.",
                ["Compute conversion rates and relative improvement for versions A and B."],
            ),
            (
                "Experiment analysis and assessment",
                "Mini-project 3: GuideXpert registration-page A/B test with synthetic data.",
                [
                    "Calculate conversion rates, absolute and relative improvement, a confidence interval, and significance.",
                    "Decide whether 10% to 12% is enough evidence to recommend Version B.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Classification and logistic regression",
        "days": [
            (
                "Classification fundamentals",
                "Regression vs classification, binary, multiclass, multilabel, class labels, and decision boundaries.",
                ["Give one example each of binary, multiclass, and multilabel classification."],
            ),
            (
                "Logistic regression and sigmoid",
                "Linear combination, sigmoid, probability, threshold, odds, log-odds, and binary cross-entropy intuition.",
                ["Implement the sigmoid function and compute σ(0), σ(2), and σ(-2) by hand."],
            ),
            (
                "Confusion matrix and manual metric calculations",
                "TP, TN, FP, FN, accuracy, precision, recall, F1, specificity, ROC-AUC, and PR curves.",
                [
                    "For the 100-customer churn example, compute accuracy and recall by hand.",
                    "Explain why 95% accuracy can still be a failed model.",
                ],
            ),
            (
                "Dataset splitting and threshold selection",
                "Train, validation, test, stratified splitting, random seeds, and threshold choice.",
                ["Create a stratified split and compare two decision thresholds."],
            ),
            (
                "Train the first classification model",
                "Train logistic regression, including a basic NumPy version after the sigmoid dry run.",
                ["Train a classifier and report precision, recall, and F1 on validation data."],
            ),
            (
                "Begin the customer churn project",
                "Major project 1 starts: define churn, prediction time, available features, costly mistakes, and baseline.",
                [
                    "Write the churn problem statement and choose a public telecom dataset.",
                    "Record which mistakes are more expensive and what the baseline model is.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Decision trees and model generalisation",
        "days": [
            (
                "Decision tree structure",
                "Root, internal nodes, leaves, splits, decision rules, depth, and pruning.",
                ["Draw a small tree and write the decision rule for one path."],
            ),
            (
                "Gini impurity and entropy",
                "Entropy, information gain, and Gini impurity.",
                ["Calculate one split manually using Gini or entropy."],
            ),
            (
                "Overfitting and underfitting",
                "Bias, variance, training error, validation error, and the bias-variance trade-off.",
                ["Train trees with several max depths and plot training vs validation performance."],
            ),
            (
                "Data leakage and validation",
                "Target leakage, future leakage, preprocessing leakage, duplicate rows, and incorrect features.",
                ["Identify at least three leakage scenarios for the churn dataset."],
            ),
            (
                "Implement a decision tree",
                "Train a decision tree with scikit-learn after understanding the split logic.",
                ["Fit a tree, inspect depth, and record validation metrics."],
            ),
            (
                "Compare logistic regression and decision tree",
                "Compare both models on identical validation data and continue the churn pipeline.",
                [
                    "Compare logistic regression and a decision tree on the same validation split.",
                    "Month 2 check: precision, recall, F1, leakage, and the initial churn pipeline.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Ensemble learning and model optimisation",
        "days": [
            (
                "KNN, Naive Bayes and SVM intuition",
                "Distance-based classification, Naive Bayes, and maximum-margin intuition.",
                ["Implement a basic KNN predictor for a tiny labelled dataset."],
            ),
            (
                "Bagging and random forests",
                "Weak learners, bootstrap sampling, bagging, and random forests.",
                ["Explain why a forest can generalise better than one deep tree."],
            ),
            (
                "Boosting and gradient boosting",
                "Boosting, gradient boosting, and XGBoost intuition.",
                ["Describe how boosting corrects previous errors, using a small residual example."],
            ),
            (
                "Regularisation",
                "Model complexity, L1, L2, ridge, lasso, and regularisation strength.",
                ["Compare ridge and lasso on the same features and note coefficient changes."],
            ),
            (
                "Cross-validation and tuning",
                "K-fold, stratified K-fold, hyperparameters, grid search, and randomised search.",
                ["Run stratified cross-validation and keep the final test set untouched."],
            ),
            (
                "Compare churn models",
                "Compare logistic regression, decision tree, random forest, and gradient boosting on identical folds.",
                [
                    "Record precision, recall, F1, PR-AUC, and training time for each model.",
                    "Do not touch the held-out test set.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Data preprocessing, feature engineering and error analysis",
        "days": [
            (
                "Data cleaning and missing values",
                "Missing values, duplicates, wrong types, invalid values, inconsistent categories, and outliers.",
                ["Clean one messy column and document every assumption."],
            ),
            (
                "Encoding and feature engineering",
                "Numerical and categorical features, one-hot encoding, ordinal encoding, created features, and multicollinearity.",
                ["Encode categoricals and create one new feature that is available at prediction time."],
            ),
            (
                "Scaling and feature selection",
                "Standardisation, min-max, robust scaling, and when scaling is required.",
                ["Scale numeric features inside a pipeline, not before the split."],
            ),
            (
                "Class imbalance",
                "Majority/minority classes, class weights, oversampling, undersampling, SMOTE intuition, and threshold adjustment.",
                ["Apply resampling only inside training data or training folds."],
            ),
            (
                "Threshold optimisation and calibration",
                "Threshold choice, probability calibration, and comparing business costs.",
                ["Compare several thresholds and document why the final one was chosen."],
            ),
            (
                "Error analysis on the churn model",
                "Build a SimpleImputer, OneHotEncoder, StandardScaler, ColumnTransformer, and Pipeline, then analyse errors.",
                [
                    "Inspect false positives, false negatives, and performance across customer groups.",
                    "Review permutation importance and a SHAP overview without treating it as proof.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Unsupervised learning and dimensionality reduction",
        "days": [
            (
                "Unsupervised learning and distance",
                "Unlabelled data, Euclidean distance, Manhattan distance, and similarity.",
                ["Compute Euclidean and Manhattan distance for two customers by hand."],
            ),
            (
                "K-means calculations",
                "Centroids, assignment, updates, and convergence.",
                ["Implement a basic K-means loop and trace one assignment/update cycle."],
            ),
            (
                "Cluster evaluation",
                "Elbow method, silhouette score, hierarchical clustering overview, and DBSCAN overview.",
                ["Compare at least three values of k with elbow and silhouette."],
            ),
            (
                "Covariance, eigenvalues and eigenvectors",
                "Covariance matrix, eigenvalues, eigenvectors, and principal components at PCA depth.",
                ["Explain what an eigenvector represents for a 2D covariance example."],
            ),
            (
                "PCA implementation",
                "Explained variance and PCA with a library after the intuition is clear.",
                ["Fit PCA and report how much variance the first components explain."],
            ),
            (
                "Customer segmentation project",
                "Mini-project 4: cluster customers by spending, frequency, tenure, and engagement.",
                [
                    "Scale features, compare clusters, justify k, interpret each cluster, and visualise with PCA.",
                    "Explain why each cluster may be useful.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Time-series forecasting and ML project completion",
        "days": [
            (
                "Time-series fundamentals",
                "Time-dependent observations, trend, seasonality, noise, cycles, and stationarity intuition.",
                ["Plot a series and label trend, seasonality, and noise."],
            ),
            (
                "Naive forecasting and moving averages",
                "Last-observed-value baseline and moving-average predictions.",
                ["Implement both baselines and compare MAE and RMSE."],
            ),
            (
                "Lag features and chronological splitting",
                "Lag features, rolling statistics, chronological split, and future leakage.",
                ["Create lag features and split by time, not at random."],
            ),
            (
                "Forecasting implementation",
                "Mini-project 5: sales forecasting with last-value and moving-average methods.",
                ["Use a public sales dataset, compare errors, and explain where each method fails."],
            ),
            (
                "Final churn model evaluation",
                "Final held-out test evaluation, error analysis, and model limitations.",
                ["Evaluate the selected churn model once on the untouched test set."],
            ),
            (
                "Churn project documentation",
                "Complete major project 1 documentation: problem, EDA, pipeline, comparison, threshold, test results, and README.",
                [
                    "Finish the churn checklist, including saved pipeline and GitHub documentation.",
                    "Month 3 check: independently plan an unfamiliar tabular ML problem.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Neural networks and deep learning",
        "days": [
            (
                "Neurons, weights and layers",
                "Artificial neurons, inputs, weights, biases, layers, and multilayer perceptrons.",
                ["Compute one neuron output by hand from inputs, weights, and bias."],
            ),
            (
                "Activation functions",
                "Sigmoid, tanh, ReLU, leaky ReLU, softmax, and why non-linearity is required.",
                ["Sketch ReLU and sigmoid and state one use of softmax."],
            ),
            (
                "Forward propagation manually",
                "Forward pass through a tiny network with a small numerical example.",
                ["Trace a two-layer forward pass on paper, then reproduce it in Python."],
            ),
            (
                "Chain rule and backpropagation",
                "Computational graphs, chain rule, backpropagation, SGD, mini-batches, epochs, and Adam.",
                ["Explain backpropagation as repeated chain rule, using one weight."],
            ),
            (
                "PyTorch training pipeline",
                "Load data, define a small network, train, and track loss. Use PyTorch only.",
                ["Write a minimal PyTorch training loop and plot training vs validation loss."],
            ),
            (
                "Neural network mini-project",
                "Mini-project 6: MNIST handwritten digit classifier.",
                [
                    "Load and normalise images, train a small network, evaluate unseen images, and inspect errors.",
                    "Note CNN, RNN, LSTM, and Transformer use cases at overview depth.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Large Language Models and Generative AI foundations",
        "days": [
            (
                "Language models and next-token prediction",
                "Generative vs discriminative models, language models, foundation models, and next-token prediction.",
                ["Explain what happens between a prompt and a generated token."],
            ),
            (
                "Tokenisation and embeddings",
                "Text preprocessing, tokens, vocabulary, token IDs, subwords, padding, truncation, and embeddings.",
                ["Tokenise a short sentence and describe what a token ID represents."],
            ),
            (
                "Cosine similarity and semantic search",
                "Dense vectors, semantic similarity, and cosine similarity connected to Week 2.",
                ["Implement cosine similarity manually and rank three short texts."],
            ),
            (
                "Transformers and attention",
                "Encoder/decoder intuition, self-attention, query/key/value, multi-head attention, positions, residuals, and layer norm.",
                ["Describe attention scores without claiming you trained a Transformer."],
            ),
            (
                "Training, inference and prompting",
                "Pretraining, SFT, instruction tuning, RLHF intuition, temperature, top-p, hallucinations, and prompt patterns.",
                ["Write a system prompt and a few-shot prompt, then compare the outputs."],
            ),
            (
                "Build and evaluate a small LLM application",
                "Call one LLM provider, return structured JSON, validate it, handle invalid output, and track latency and tokens.",
                [
                    "Use Gemini or Ollama. Do not add multiple providers.",
                    "Reject invalid JSON and record response time.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Retrieval-Augmented Generation and vector databases",
        "days": [
            (
                "RAG architecture and use cases",
                "Knowledge limits, outdated information, private documents, hallucinations, grounding, and citations.",
                ["Draw the RAG flow from documents to an answer with citations."],
            ),
            (
                "Document extraction and chunking",
                "PDF extraction, cleaning, metadata, fixed and recursive chunking, overlap, and document IDs.",
                ["Extract one document and split it into overlapping chunks."],
            ),
            (
                "Embeddings and vector storage",
                "Embedding generation, vector storage, FAISS, and metadata.",
                ["Embed the chunks with Sentence Transformers and store them in FAISS."],
            ),
            (
                "Semantic retrieval",
                "Query embeddings, nearest neighbours, top-k retrieval, and metadata filtering.",
                ["Retrieve top-k chunks for three questions and inspect relevance."],
            ),
            (
                "LLM integration and citations",
                "Grounded prompt, generation, citations, and missing-information handling.",
                ["Build a prompt that answers only from retrieved passages and cites sources."],
            ),
            (
                "End-to-end RAG implementation",
                "Major project 2 starts: React, FastAPI, Gemini or Ollama, Sentence Transformers, FAISS, and a database.",
                [
                    "Build the retrieval pipeline manually before adding LangChain.",
                    "Connect ingestion, embeddings, search, generation, and citations.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "RAG evaluation, AI frameworks and agent fundamentals",
        "days": [
            (
                "RAG evaluation dataset",
                "Create 20 questions: 8 factual, 4 multi-passage, 4 rephrased, and 4 unanswerable.",
                ["Write expected answers and expected sources for all 20 questions."],
            ),
            (
                "Retrieval and answer evaluation",
                "Retrieval accuracy, recall at K, context relevance, answer correctness, faithfulness, and citation correctness.",
                ["Score retrieval separately from generation for the evaluation set."],
            ),
            (
                "Hallucinations and failure analysis",
                "Separate retrieval failures from generation failures, and record latency and tokens.",
                ["For every failed question, write the failure reason."],
            ),
            (
                "Frameworks and tool calling",
                "LangChain prompt templates, retrievers, parsers, chains, conversation history, and tool/function calling overview.",
                ["Rebuild one RAG step with LangChain only after the manual pipeline works."],
            ),
            (
                "Agent and fine-tuning fundamentals",
                "Agents, state, memory, human approval, LangGraph overview, MCP overview, LoRA/QLoRA, and RAG vs fine-tuning.",
                ["Write when you would choose RAG instead of fine-tuning."],
            ),
            (
                "Final project testing and documentation",
                "Finish major project 2: UI, API validation, evaluation report, and GitHub documentation.",
                [
                    "Test missing-information handling, invalid input, and citation correctness.",
                    "Month 4 check: neural networks explained, RAG application tested.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Cloud computing and Azure fundamentals",
        "days": [
            (
                "Cloud fundamentals",
                "On-premises vs cloud, public/private/hybrid, scalability, elasticity, availability, and fault tolerance.",
                ["Explain elasticity with an example from model serving."],
            ),
            (
                "Cloud service models",
                "IaaS, PaaS, SaaS, serverless, and shared responsibility.",
                ["Classify a VM, App Service, and a finished SaaS product."],
            ),
            (
                "Azure architecture",
                "Accounts, subscriptions, regions, availability zones, resource groups, and Azure Resource Manager.",
                ["Sketch the Azure hierarchy for one ML project."],
            ),
            (
                "Compute and storage",
                "Virtual machines, App Service, Functions, Blob Storage, storage accounts, VNets, and Azure SQL.",
                ["Choose compute and storage for training data vs a prediction API."],
            ),
            (
                "Identity and permissions",
                "Entra ID, authentication, authorisation, RBAC, managed identities, Key Vault, budgets, and cost monitoring.",
                ["List who can read data, train, and deploy, and where secrets live."],
            ),
            (
                "Architecture design and practical lab",
                "Design the cloud architecture for the churn system: data, training, artifacts, serving, access, and cost.",
                [
                    "Use a lab or approved budget only, then remove unused compute.",
                    "If cloud access is missing, complete the architecture on paper and locally.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Azure SQL Database and data engineering fundamentals",
        "days": [
            (
                "Database fundamentals",
                "Relational vs non-relational, structured/semi-structured/unstructured data, OLTP, and OLAP.",
                ["Classify the churn tables as OLTP or analytical use."],
            ),
            (
                "Azure data services",
                "Azure SQL, Blob Storage, Data Lake, Cosmos DB overview, warehouses, lakes, and lakehouse architecture.",
                ["State where raw files, cleaned tables, and model artifacts would live."],
            ),
            (
                "Advanced SQL revision",
                "Multi-table joins, CTEs, window functions, dates, indexes, execution plans, and query optimisation basics.",
                ["Rewrite one feature query with a CTE and a window function."],
            ),
            (
                "Data pipelines",
                "Ingestion, ETL, ELT, batch, streaming overview, data quality, schema, and feature preparation.",
                ["Draw a batch pipeline from raw customer events to a training table."],
            ),
            (
                "SQL feature preparation",
                "Create a training dataset from Customers, Transactions, and Churn outcomes.",
                ["Build total transactions, average value, recency, tenure, and frequency using only pre-prediction data."],
            ),
            (
                "Customer training dataset",
                "Finish the three-table feature exercise locally if Azure SQL is unavailable.",
                [
                    "Verify every feature uses information available before the prediction date.",
                    "Save the query and a sample of the resulting training table.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Azure Machine Learning",
        "days": [
            (
                "Azure ML fundamentals",
                "Workspaces, compute instances, clusters, datastores, data assets, environments, and training scripts.",
                ["Convert the churn notebook into a Python training script."],
            ),
            (
                "Experiment management",
                "Jobs, parameters, metrics, logs, artifacts, comparison, and reproducibility.",
                ["Run or dry-run a training job and log evaluation metrics."],
            ),
            (
                "Model management",
                "Registry, versioning, metadata, evaluation, and promotion.",
                ["Describe how two model versions would be compared before promotion."],
            ),
            (
                "ML pipelines",
                "Data preparation, training, evaluation, registration, and deployment stages.",
                ["Write the pipeline stages for the churn project."],
            ),
            (
                "Reuse the churn project",
                "Configure parameters, run training, save artifacts, and register a version if access permits.",
                ["Do not start a new project solely for Azure."],
            ),
            (
                "Compare two experiments",
                "Compare two churn experiments and record parameters, metrics, and artifacts.",
                [
                    "If Azure ML is unavailable, compare two local MLflow or script runs.",
                    "Keep a record of what was actually executed.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Deployment and MLOps",
        "days": [
            (
                "Model deployment",
                "Serialisation, batch vs real-time inference, REST, FastAPI, request validation, and model loading.",
                ["Load the saved churn pipeline and return one prediction from a function."],
            ),
            (
                "Containerisation",
                "Docker images, containers, Dockerfiles, dependencies, and environment variables.",
                ["Write a Dockerfile for the prediction API."],
            ),
            (
                "MLOps fundamentals",
                "Model and data versioning, CI/CD basics, tests, monitoring, drift, retraining, and rollback.",
                ["Define one data-drift signal and one rollback condition."],
            ),
            (
                "Prediction API endpoints",
                "Implement GET /health, GET /model-info, POST /predict, and POST /predict-batch.",
                ["Return model version metadata from /model-info."],
            ),
            (
                "API tests and failure cases",
                "Test valid input, missing features, invalid types, unexpected categories, load failures, and response consistency.",
                ["Record each failure case and the API response."],
            ),
            (
                "Local or Azure deployment",
                "Deploy with Docker locally, or an Azure endpoint if lab access and budget allow.",
                [
                    "Month 5 check: serve, containerise, and explain monitoring and rollback.",
                    "Do not claim a cloud deployment you did not verify.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Apache Spark and Databricks",
        "days": [
            (
                "Big data fundamentals",
                "Single-machine limits, distributed computing, partitioning, horizontal and vertical scaling.",
                ["Explain why pandas can fail on a large customer table."],
            ),
            (
                "Apache Spark architecture",
                "Driver, executors, clusters, partitions, transformations, actions, lazy evaluation, caching, and shuffles.",
                ["Classify five Spark operations as transformations or actions."],
            ),
            (
                "PySpark DataFrames",
                "SparkSession, reading CSV/JSON, select, filter, new columns, groupBy, aggregations, joins, and windows.",
                ["Load customer data in PySpark and compute one grouped feature."],
            ),
            (
                "Databricks and Delta Lake",
                "Workspaces, notebooks, compute, Spark SQL, Delta tables, ACID, schema enforcement, time travel, and medallion layers.",
                ["Describe bronze, silver, and gold for customer records."],
            ),
            (
                "Bronze to gold pipeline",
                "Ingest raw records, clean, remove duplicates, aggregate, and generate features.",
                ["Use local PySpark if Databricks access is unavailable."],
            ),
            (
                "ML training dataset from the pipeline",
                "Write the gold layer as an ML training dataset and store Delta tables where supported.",
                [
                    "Save the pipeline steps and a sample of the training dataset.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Databricks Machine Learning and MLflow",
        "days": [
            (
                "MLflow tracking",
                "Experiments, runs, parameters, metrics, artifacts, tags, and run comparison.",
                ["Log parameters and metrics for one churn training run."],
            ),
            (
                "Model lifecycle",
                "Packaging, signatures, registry, versions, reproducible training, and deployment concepts.",
                ["Save the selected model with its input signature if the tooling allows."],
            ),
            (
                "Databricks ML workflows",
                "Feature preparation, training datasets, tracking, evaluation, scheduled jobs, orchestration, and feature store overview.",
                ["Outline a scheduled retraining job for the churn model."],
            ),
            (
                "Spark feature preparation",
                "Prepare customer features with Spark and split training and validation data.",
                ["Keep the split reproducible and documented."],
            ),
            (
                "Train and log two models",
                "Train at least two models, log metrics, and compare experiments.",
                ["Select a model using recorded metrics, not memory."],
            ),
            (
                "Save the selected model",
                "Compare Azure, SQL, Blob, Azure ML, Databricks, Spark, PySpark, Delta, MLflow, FastAPI, and Docker responsibilities.",
                [
                    "Write the technology comparison table in your notes.",
                    "Save the selected churn model and the experiment comparison.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Portfolio development and project refinement",
        "days": [
            (
                "Clean churn project code",
                "Refactor the churn platform: input, probability, risk class, feature explanation, batch prediction, model version, and report.",
                ["Remove unused notebooks and keep the training path reproducible."],
            ),
            (
                "Complete churn evaluation and README",
                "Write the churn README with the mandatory 16-section structure and only verified results.",
                ["Add architecture, evaluation method, actual results, failures, and limitations."],
            ),
            (
                "Clean RAG implementation",
                "Polish document upload, processing, semantic search, answers, citations, history, and missing-information handling.",
                ["Fix the highest-impact RAG failure from the Week 16 evaluation."],
            ),
            (
                "Complete RAG evaluation and README",
                "Finish the RAG README and evaluation report using the 20-question set.",
                ["Separate retrieval failures from generation failures in the report."],
            ),
            (
                "API testing and deployment checks",
                "Retest both project APIs and record what is actually deployed.",
                ["Test health, prediction or query, invalid input, and model/document loading failures."],
            ),
            (
                "GitHub cleanup and project demonstrations",
                "Clean both repositories and rehearse a short demo of each project.",
                [
                    "Do not start a new major project this week.",
                    "Prepare screenshots or a demo script.",
                    "Score the week with the Saturday 100-mark self-assessment.",
                ],
            ),
        ],
    },
    {
        "title": "Interview and placement preparation",
        "days": [
            (
                "Mathematics and statistics revision",
                "Conditional probability, Bayes, expected value, variance, distributions, CLT, confidence intervals, p-values, A/B tests, and correlation.",
                ["Answer eight interview questions without notes, then check gaps."],
            ),
            (
                "Machine learning revision",
                "Regression, logistic regression, gradient descent, trees, forests, boosting, KNN, SVM, clustering, PCA, overfitting, leakage, and metrics.",
                ["Explain four algorithms and one failure mode for each."],
            ),
            (
                "Deep learning and Generative AI revision",
                "Networks, activations, backpropagation, optimisers, Transformers, attention, tokenisation, embeddings, RAG, fine-tuning, hallucinations, agents, and MCP.",
                ["Walk through a RAG answer from question to citation."],
            ),
            (
                "SQL and Python timed practice",
                "Joins, aggregation, subqueries, CTEs, windows, ranking, dates, missing data, pandas, and NumPy.",
                ["Solve a timed set covering joins, windows, and one pandas transformation."],
            ),
            (
                "Cloud and project interviews",
                "Azure, SQL, Azure ML, Databricks, Spark, Delta, MLflow, Docker, FastAPI, deployment, drift, monitoring, and retraining.",
                ["Explain the churn architecture from data to monitoring."],
            ),
            (
                "Mock interviews",
                "Technical mock, then project mock, then document remaining weaknesses.",
                [
                    "Mock 1: maths/stats, ML, SQL, and Generative AI.",
                    "Mock 2: introduction, churn project, RAG project, and deployment questions.",
                    "Use the remaining time to write the weakness list. Score the week.",
                ],
            ),
        ],
    },
]


def phase_for_week(week_number):
    return PHASES[(week_number - 1) // 4]


def weekday_tasks(topic, focus, extras, day_index, week_number):
    recall = (
        "Recall yesterday's concepts for 10 minutes before opening notes."
        if not (week_number == 1 and day_index == 0)
        else "Start with the prerequisite assessment. Do not collect extra resources today."
    )
    tasks = [
        recall,
        f"Learn {topic}: {focus}",
        "Work a small numerical example by hand and trace every intermediate value.",
        "Implement or solve the day's exercise independently before asking for a full solution.",
        "Record doubts, key takeaways, and one explanation you can give without notes.",
    ]
    tasks.extend(extras)
    return tasks


def saturday_tasks(topic, focus, extras):
    tasks = [
        f"Project and practice: {topic}. {focus}",
        "Revise the week's concepts without notes and re-implement the essential calculation.",
        "Self-assess: concepts 20, mathematics 20, manual problems 15, implementation 20, application 15, explanation 10.",
        "If the score is below 80, list the weak topics to revise before the next dependent lesson.",
        "Record doubts and the week's key takeaways.",
    ]
    tasks.extend(extras)
    return tasks


def build_days():
    days = []
    for week_index, week in enumerate(WEEKS, start=1):
        phase_id, phase_name, _ = phase_for_week(week_index)
        week_title = f"Week {week_index} — {week['title']}"
        for day_index, (topic, focus, extras) in enumerate(week["days"]):
            saturday = day_index == 5
            days.append(
                {
                    "phase": phase_id,
                    "phaseName": phase_name,
                    "weekTitle": week_title,
                    "topic": topic,
                    "tasks": saturday_tasks(topic, focus, extras)
                    if saturday
                    else weekday_tasks(topic, focus, extras, day_index, week_index),
                    "minutes": 150 if saturday else 90,
                    "practice": saturday,
                    "focus": focus,
                }
            )
    return days


def leaf(topic_id, name, what, learn, exit_text, prereqs=None):
    return {
        "id": topic_id,
        "name": name,
        "priority": "MUST",
        "children": [],
        "what": what,
        "learn": learn,
        "exit": exit_text,
        "prereqs": prereqs or [],
    }


def build_skill_catalog(days):
    roadmap = []
    previous_leaf = None
    for phase_id, phase_name, outcome in PHASES:
        skill_id = phase_id - 1
        phase_days = [day for day in days if day["phase"] == phase_id]
        week_numbers = sorted({(days.index(day) // 6) + 1 for day in phase_days})
        topics = []
        for week_number in week_numbers:
            week_days = days[(week_number - 1) * 6 : week_number * 6]
            children = []
            for offset, day in enumerate(week_days):
                day_num = (week_number - 1) * 6 + offset + 1
                prereqs = [previous_leaf] if previous_leaf else []
                node = leaf(
                    f"d{day_num}",
                    day["topic"],
                    day["focus"],
                    day["tasks"][:3],
                    "You can explain the day's idea and complete its exercise without copying a solution.",
                    prereqs,
                )
                children.append(node)
                previous_leaf = node["id"]
            topics.append(
                {
                    "id": f"w{week_number}",
                    "name": week_days[0]["weekTitle"],
                    "priority": "MUST",
                    "children": children,
                    "what": week_days[0]["weekTitle"],
                    "learn": [day["topic"] for day in week_days],
                    "exit": "Saturday assessment is complete and weak topics are listed.",
                    "prereqs": [],
                }
            )
        start_week = week_numbers[0]
        end_week = week_numbers[-1]
        roadmap.append(
            {
                "id": skill_id,
                "name": phase_name,
                "short": phase_name,
                "weeks": f"Weeks {start_week}–{end_week}",
                "w0": start_week,
                "w1": end_week,
                "hours": "10 hours/week",
                "group": ["foundation", "statistics", "ml", "specialization", "mlops", "career"][skill_id],
                "color": ["foundation", "stats", "ml", "spec", "mlops", "career"][skill_id],
                "outcome": outcome,
                "note": "Six study days, Sundays off. Weekdays are 90 minutes; Saturday is 150 minutes.",
                "milestone": outcome,
                "exit": f"Gate {skill_id}: complete the month criteria for {phase_name}.",
                "topics": topics,
            }
        )

    gates = [
        {
            "id": 0,
            "name": "Mathematical foundations",
            "rule": "Month 1 is complete only if the first model can be explained and trained.",
            "checks": [
                "Understand vectors and matrices.",
                "Solve conditional probability problems.",
                "Explain gradient descent without notes.",
                "Implement a simple regression model and complete the student marks predictor.",
            ],
        },
        {
            "id": 1,
            "name": "Statistics and supervised ML",
            "rule": "Month 2 requires both statistical reasoning and a first classifier.",
            "checks": [
                "Explain variance, distributions, confidence intervals, and p-values.",
                "Perform a basic A/B test.",
                "Calculate precision, recall, and F1 manually.",
                "Train logistic regression and a decision tree, and identify leakage.",
            ],
        },
        {
            "id": 2,
            "name": "Advanced ML and evaluation",
            "rule": "Month 3 is complete when an unfamiliar tabular dataset can be planned independently.",
            "checks": [
                "Compare models with identical validation folds.",
                "Build a preprocessing pipeline without leakage.",
                "Complete segmentation and forecasting mini-projects.",
                "Finish the churn project evaluation and documentation.",
            ],
        },
        {
            "id": 3,
            "name": "Deep learning and Generative AI",
            "rule": "Month 4 is introductory depth with a tested RAG application.",
            "checks": [
                "Trace a neural-network forward pass and explain backpropagation.",
                "Implement cosine similarity and a small LLM application.",
                "Build a manual RAG pipeline with citations.",
                "Evaluate 20 questions and separate retrieval failures from generation failures.",
            ],
        },
        {
            "id": 4,
            "name": "Azure and MLOps",
            "rule": "Month 5 is complete when the existing model can be packaged and served.",
            "checks": [
                "Explain Azure architecture, compute, storage, and identity.",
                "Prepare training features with SQL.",
                "Run a reproducible training script and track experiments.",
                "Serve the model through an API and containerise it.",
            ],
        },
        {
            "id": 5,
            "name": "Databricks, portfolio and placements",
            "rule": "Month 6 ends with Spark practice, polished projects, and mock interviews.",
            "checks": [
                "Build a bronze-silver-gold data pipeline.",
                "Track churn experiments with MLflow.",
                "Polish both portfolio projects without unverified claims.",
                "Complete the two mock interviews and write remaining weaknesses.",
            ],
        },
    ]

    def project(n, name, title, week, problem, dataset, skills):
        return {
            "id": f"pj{n}",
            "n": n,
            "name": name,
            "title": title,
            "problem": problem,
            "dataset": dataset,
            "context": f"Scheduled in week {week} of the 24-week roadmap.",
            "skills": skills,
            "analysis": "Follow the seven-step method: problem, intuition, mathematics, dry run, scratch implementation, library comparison, independent explanation.",
            "models": "Use the model named in that week's roadmap. Do not add extra frameworks.",
            "evaluation": "Report the metric named in the project brief and keep a held-out set where the roadmap requires it.",
            "deployment": "Local implementation is enough unless a later Azure or Docker week asks you to reuse this project.",
            "readme": "Use the 16-section README structure for major projects. Do not claim unverified accuracy or deployment.",
            "recruiters": "A clear problem, baseline, evaluation, limitations, and honest results.",
            "mistakes": "Copying a notebook, leaking future information, and reporting accuracy without error analysis.",
            "portfolio": "You can explain the work without notes and reproduce the core calculation.",
        }

    projects = [
        project(1, "Student Marks Predictor", "Predict marks from study-related features", 4, "Train and evaluate a first regression model.", "A small study-hours dataset, public or self-made.", "Linear regression, MAE, MSE, RMSE, train/test split."),
        project(2, "Exploratory Data Analysis", "Describe a public customer or student dataset", 5, "Inspect quality, distributions, outliers, and correlations.", "A public customer or student dataset.", "pandas, summary statistics, visualisation, written observations."),
        project(3, "Website Conversion A/B Testing", "Evaluate two GuideXpert registration pages", 6, "Decide whether Version B has reliable evidence of improvement.", "Synthetic visitors and registrations from the roadmap table.", "Conversion rates, confidence intervals, hypothesis testing."),
        project(4, "Customer Churn Prediction", "Predict which telecom customers will leave", 12, "Build, compare, and document a churn classifier.", "A public telecommunications churn dataset.", "Classification metrics, leakage control, pipelines, error analysis."),
        project(5, "Customer Segmentation", "Group customers by value and behaviour", 11, "Find interpretable customer clusters.", "Customer spending, frequency, tenure, and engagement.", "Scaling, K-means, silhouette, PCA visualisation."),
        project(6, "Sales Forecasting", "Forecast daily or monthly sales", 12, "Beat or explain a naive baseline.", "A public daily or monthly sales dataset.", "Chronological split, lag features, MAE, RMSE."),
        project(7, "Handwritten Digit Classifier", "Classify MNIST digits with a small network", 13, "Train and inspect a first neural network.", "MNIST.", "PyTorch, normalisation, loss curves, error inspection."),
        project(8, "RAG-Based AI Knowledge Assistant", "Answer questions from supplied documents", 16, "Build and evaluate a document-grounded assistant.", "Public educational or technical documents.", "Chunking, embeddings, FAISS, citations, RAG evaluation."),
    ]

    catalog_days = []
    for index, day in enumerate(days, start=1):
        catalog_days.append(
            {
                "day": index,
                "topic": day["topic"],
                "concepts": day["focus"],
                "practice": day["tasks"][3] if len(day["tasks"]) > 3 else day["tasks"][-1],
                "output": "Notes, a completed exercise, and recorded doubts.",
                "time": "2.5 h" if day["practice"] else "1.5 h",
                "exit": "You can explain the day's topic without notes.",
            }
        )

    view = {
        "title": "24-week roadmap · Months 1–6",
        "summary": "Ten hours a week, six study days, Sundays off. Day 1 is Monday 4 January 2027. The optional 8-week Generative AI specialisation starts after this foundation.",
        "phases": [0, 1, 2, 3, 4, 5],
        "gates": [0, 1, 2, 3, 4, 5],
        "rows": [
            {"when": "Month 1 · weeks 1–4", "focus": "Mathematics and first ML model", "out": "Regression mini-project and gradient descent explained"},
            {"when": "Month 2 · weeks 5–8", "focus": "Statistics and supervised learning", "out": "A/B test, classifiers, and the churn pipeline started"},
            {"when": "Month 3 · weeks 9–12", "focus": "Advanced ML and model evaluation", "out": "Churn project completed, plus segmentation and forecasting"},
            {"when": "Month 4 · weeks 13–16", "focus": "Deep learning and Generative AI", "out": "MNIST classifier and tested RAG assistant"},
            {"when": "Month 5 · weeks 17–20", "focus": "Azure and MLOps", "out": "Training script, API, Docker, and monitoring notes"},
            {"when": "Month 6 · weeks 21–24", "focus": "Databricks, portfolio, and placements", "out": "Spark pipeline, MLflow comparison, polished projects, mock interviews"},
        ],
        "outcome": "Entry-level Data Science and Applied AI Engineering: you can understand, implement, evaluate, and deploy a solution independently.",
    }

    return {
        "roadmap": roadmap,
        "projects": projects,
        "gates": gates,
        "skills": [
            {"name": "Mathematics for ML", "priority": "MUST", "why": "Regression, PCA, and gradient descent depend on it.", "ready": "Vectors, matrices, derivatives, and a manual gradient-descent trace."},
            {"name": "Probability and statistics", "priority": "MUST", "why": "Interviews and honest evaluation depend on it.", "ready": "Conditional probability, Bayes, confidence intervals, p-values, and A/B tests."},
            {"name": "Machine learning", "priority": "MUST", "why": "The core of the first portfolio project.", "ready": "Regression, classification, trees, ensembles, leakage control, and metric choice."},
            {"name": "Deep learning and Generative AI", "priority": "MUST", "why": "Applied AI roles expect LLM and RAG literacy.", "ready": "A trained small network, cosine similarity, and a tested RAG assistant."},
            {"name": "SQL and Python", "priority": "MUST", "why": "Data work and interviews both require them.", "ready": "Joins, windows, pandas transformations, and from-scratch numerical implementations."},
            {"name": "Azure and MLOps", "priority": "SHOULD", "why": "The roadmap uses Azure as the cloud platform.", "ready": "Architecture, training jobs, API serving, Docker, drift, and rollback."},
            {"name": "Databricks and Spark", "priority": "SHOULD", "why": "Month 6 uses distributed data preparation.", "ready": "PySpark transformations, Delta layers, and MLflow tracking."},
            {"name": "Portfolio communication", "priority": "MUST", "why": "Projects only help if they can be explained.", "ready": "Two documented projects and two mock interviews."},
        ],
        "tracks": [
            {
                "name": "Track A · Mathematics to first model",
                "color": "var(--c-foundation)",
                "blurb": "Algebra, linear algebra, probability, then gradient descent.",
                "steps": [
                    {"name": "Algebra", "topic": "d2"},
                    {"name": "Dot product", "topic": "d9"},
                    {"name": "Bayes", "topic": "d17"},
                    {"name": "Gradient descent", "topic": "d22"},
                ],
            },
            {
                "name": "Track B · Statistics and classical ML",
                "color": "var(--c-ml)",
                "blurb": "Describe data, test claims, then classify and evaluate.",
                "steps": [
                    {"name": "EDA", "topic": "d30"},
                    {"name": "A/B testing", "topic": "d36"},
                    {"name": "Logistic regression", "topic": "d38"},
                    {"name": "Churn project", "topic": "d72"},
                ],
            },
            {
                "name": "Track C · Generative AI",
                "color": "var(--c-spec)",
                "blurb": "Neural networks, LLM basics, then a tested RAG assistant.",
                "steps": [
                    {"name": "Neural networks", "topic": "d78"},
                    {"name": "Embeddings", "topic": "d81"},
                    {"name": "RAG", "topic": "d90"},
                    {"name": "RAG evaluation", "topic": "d96"},
                ],
            },
            {
                "name": "Track D · Cloud and portfolio",
                "color": "var(--c-mlops)",
                "blurb": "Serve the existing projects, then prepare for interviews.",
                "steps": [
                    {"name": "Azure architecture", "topic": "d102"},
                    {"name": "Deployment", "topic": "d120"},
                    {"name": "MLflow", "topic": "d127"},
                    {"name": "Mock interviews", "topic": "d144"},
                ],
            },
        ],
        "views": {"24": view, "12": view, "18": view},
        "path": [
            "MATHEMATICS",
            "STATISTICS",
            "MACHINE LEARNING",
            "DEEP LEARNING",
            "GENERATIVE AI AND RAG",
            "AZURE AND MLOPS",
            "DATABRICKS",
            "PORTFOLIO AND INTERVIEWS",
        ],
        "closing": {
            "outcome": "This 24-week foundation is aimed at internships and entry-level Applied AI, AI software, and full-stack AI roles. It is not advanced specialisation.",
            "limit": "Advanced Generative AI, agents, MCP, and fine-tuning need the optional 8-week path after week 24. Certificates without implementation do not count.",
            "early": [
                "Collecting multiple courses for the same topic.",
                "Using AI to generate a full implementation before attempting it.",
                "Starting LangChain before a manual RAG pipeline works.",
                "Learning AWS, Azure, and Google Cloud at the same time.",
                "Reporting accuracy without checking leakage.",
            ],
        },
        "days": catalog_days,
    }


def write_skill_html(catalog):
    html = SKILL_HTML.read_text()
    marker = "const DATA = "
    start = html.find(marker)
    end = html.find(";\n", start)
    if start < 0 or end < 0:
        raise SystemExit("Could not find DATA in skill-system.html")
    updated = html[:start] + marker + json.dumps(catalog, ensure_ascii=False) + html[end:]
    SKILL_HTML.write_text(updated)
    SKILL_DATA_JSON.write_text(json.dumps(catalog, indent=2, ensure_ascii=False) + "\n")


def main():
    if len(WEEKS) != 24:
        raise SystemExit(f"Expected 24 weeks, found {len(WEEKS)}")
    days = build_days()
    if len(days) != 144:
        raise SystemExit(f"Expected 144 days, found {len(days)}")
    payload = [{k: v for k, v in day.items() if k != "focus"} for day in days]
    text = json.dumps(payload, indent=2, ensure_ascii=False) + "\n"
    BACKEND_DAYS.write_text(text)
    FRONTEND_DAYS.write_text(text)
    catalog = build_skill_catalog(days)
    write_skill_html(catalog)
    print(f"Wrote {len(payload)} days and {len(catalog['roadmap'])} skill phases")


if __name__ == "__main__":
    main()
