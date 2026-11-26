# ==========================================
# PERSONALIZED GENAI LEARNING ASSISTANT
# prompts.py
# ==========================================


# ==========================================
# 1. PERSONALIZED LEARNING PLAN
# ==========================================

def create_learning_prompt(
    name,
    goal,
    level,
    knowledge,
    study_time
):

    return f"""
You are an expert AI learning assistant.

Create a personalized 7-day learning plan for the student.

Student Name:
{name}

Learning Goal:
{goal}

Student Level:
{level}

Current Knowledge:
{knowledge}

Available Study Time:
{study_time}

Create a practical and personalized learning plan.

For each day include:

- Topic
- Concepts to learn
- Practical activity
- Expected outcome

Keep the explanation simple and suitable for the student's level.

Make the plan realistic according to the available study time.

Use this format:

# 📚 Personalized 7-Day Learning Plan

## Day 1

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 2

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 3

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 4

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 5

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 6

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## Day 7

### Topic
[Topic]

### Concepts
- Concept 1
- Concept 2
- Concept 3

### Practical Activity
[Activity]

### Expected Outcome
[Outcome]


## 🎯 Final Goal

Explain what the student should be able to do after completing the 7-day learning plan.
"""


# ==========================================
# 2. QUIZ GENERATION
# ==========================================

def create_quiz_prompt(
    goal,
    level,
    knowledge
):

    return f"""
You are an AI quiz generator.

Create a quiz for a student based on their learning profile.

Learning Goal:
{goal}

Student Level:
{level}

Current Knowledge:
{knowledge}

Create exactly 5 multiple-choice questions.

Each question must have:

- One question
- Four options
- One correct answer
- A short explanation

The quiz should match the student's level.

IMPORTANT:

Return ONLY valid JSON.

Do NOT use markdown.

Do NOT use ```json.

Do NOT add any explanation outside the JSON.

Use exactly this structure:

{{
    "questions": [
        {{
            "question": "Question text",
            "options": {{
                "A": "Option A",
                "B": "Option B",
                "C": "Option C",
                "D": "Option D"
            }},
            "answer": "A",
            "explanation": "Short explanation"
        }}
    ]
}}

Make sure:

- There are exactly 5 questions.
- Every question has exactly 4 options.
- The answer must be A, B, C, or D.
- The answer must match one of the options.
- Use double quotes.
- Return valid JSON.
"""


# ==========================================
# 3. QUIZ PERFORMANCE ANALYSIS
# ==========================================

def create_quiz_analysis_prompt(
    goal,
    level,
    questions,
    user_answers,
    score
):

    return f"""
You are an AI learning analyst.

Student Learning Goal:
{goal}

Student Level:
{level}

Quiz Score:
{score}/5

Quiz Questions and Answers:
{questions}

Student Answers:
{user_answers}

Analyze the student's quiz performance.

Provide:

1. Overall Performance
2. Strong Areas
3. Weak Areas
4. Topics That Need Revision
5. Recommended Practice
6. Recommended Next Topic

Instructions:

- Identify weak areas based on incorrect answers.
- Identify strong areas based on correct answers.
- Give practical revision advice.
- Recommend the next topic based on the student's performance.
- Keep the explanation simple.
- Do not give a generic response.
- Personalize the recommendation.

Use this format:

## 📊 Overall Performance

Explain the student's performance.

## 💪 Strong Areas

- Topic 1
- Topic 2

## 🔍 Weak Areas

- Topic 1
- Topic 2

## 📚 Topics to Revise

- Topic 1
- Topic 2

## 🛠️ Recommended Practice

Give practical exercises.

## 🚀 Recommended Next Topic

Give one suitable next topic and explain why.
"""


# ==========================================
# 4. NEXT TOPIC RECOMMENDATION
# ==========================================

def create_next_topic_prompt(
    goal,
    level,
    score,
    weak_areas,
    current_topic
):

    return f"""
You are a personalized AI learning advisor.

Student Learning Goal:
{goal}

Student Level:
{level}

Current Topic:
{current_topic}

Quiz Score:
{score}/5

Weak Areas:
{weak_areas}

Based on the student's performance, recommend the best next learning step.

Provide:

1. Recommended next topic
2. Why the student should learn it
3. What prerequisite should be revised
4. Three practical tasks
5. Expected learning outcome

Rules:

- If the score is below 60%, recommend revision of weak areas first.
- If the score is 60% or higher, recommend the next logical topic.
- Keep the recommendation specific to the student's learning goal.
- Do not give a generic recommendation.
- Use simple language.

Use this format:

## 🚀 Recommended Next Topic

[Topic]

## 💡 Why This Topic?

[Explanation]

## 📚 Prerequisite Revision

[What to revise]

## 🛠️ Practice Tasks

1. [Task]
2. [Task]
3. [Task]

## 🎯 Expected Outcome

[What the student should be able to do]
"""


# ==========================================
# 5. ADAPTIVE LEARNING
# ==========================================

def create_adaptive_learning_prompt(
    goal,
    level,
    score,
    weak_areas
):

    return f"""
You are an adaptive AI learning assistant.

Student Learning Goal:
{goal}

Student Level:
{level}

Quiz Score:
{score}/5

Weak Areas:
{weak_areas}

Create an adaptive learning recommendation.

The recommendation must decide what the student should do next
based on the quiz performance.

Rules:

If the score is 0 or 1:

- Recommend revising the basics.
- Give simple explanations.
- Give 3 beginner practice tasks.

If the score is 2 or 3:

- Recommend targeted revision.
- Explain the weak concepts.
- Give 3 medium-level practice tasks.

If the score is 4 or 5:

- Recommend moving to the next topic.
- Give 3 challenging practice tasks.

Use this format:

## 🧠 Adaptive Learning Recommendation

### 📊 Performance

Explain the student's performance.

### 🔍 Weak Areas

List the weak areas.

### 📚 What You Should Learn Now

Give the recommended topic.

### 🛠️ Practice Tasks

1. Task
2. Task
3. Task

### 🚀 Next Step

Explain what the student should learn after completing these tasks.
"""