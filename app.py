import streamlit as st
import json
from prompts import (
    create_learning_prompt,
    create_quiz_prompt,
    create_quiz_analysis_prompt,
    create_next_topic_prompt,
    create_adaptive_learning_prompt
)
from ai_engine import generate_response


# ==========================================
# PAGE SETTINGS
# ==========================================

st.set_page_config(
    page_title="Personalized GenAI Learning Assistant",
    page_icon="🎓",
    layout="wide"
)


# ==========================================
# TITLE
# ==========================================

st.title("🎓 Personalized GenAI Learning Assistant")

st.write(
    "An AI-powered learning assistant that creates "
    "personalized learning plans, provides AI tutoring, "
    "and generates interactive MCQ quizzes."
)


# ==========================================
# STUDENT PROFILE
# ==========================================

st.header("👤 Student Profile")

name = st.text_input(
    "Student Name",
    placeholder="Enter your name"
)

goal = st.text_input(
    "What do you want to learn?",
    placeholder="Example: Python, Machine Learning, Generative AI"
)

level = st.selectbox(
    "Current Level",
    [
        "Beginner",
        "Intermediate",
        "Advanced"
    ]
)

knowledge = st.text_area(
    "What do you already know?",
    placeholder="Example: I know Python basics"
)

study_time = st.number_input(
    "Study hours per day",
    min_value=1,
    max_value=12,
    value=2
)


# ==========================================
# PERSONALIZED LEARNING PLAN
# ==========================================

if st.button("🚀 Generate Learning Plan"):

    if not name or not goal or not knowledge:

        st.warning(
            "⚠️ Please fill in all the fields."
        )

    else:

        prompt = create_learning_prompt(
            name=name,
            goal=goal,
            level=level,
            knowledge=knowledge,
            study_time=study_time
        )

        with st.spinner(
            "🤖 Creating your personalized learning plan..."
        ):

            try:

                result = generate_response(prompt)

                st.success(
                    "✅ Learning plan generated!"
                )

                st.divider()

                st.header(
                    "📚 Your Personalized Learning Plan"
                )

                st.markdown(result)

            except Exception as e:

                st.error(
                    f"❌ Error: {e}"
                )


# ==========================================
# AI TUTOR
# ==========================================

st.divider()

st.header("🤖 AI Tutor")

st.write(
    "Ask the AI Tutor any question related to your learning topic."
)

question = st.text_area(
    "Ask your question",
    placeholder="Example: What is a neural network?"
)


if st.button("💬 Ask AI Tutor"):

    if not question:

        st.warning(
            "⚠️ Please enter a question."
        )

    else:

        tutor_prompt = f"""
You are a helpful AI tutor.

Student learning goal:
{goal}

Student level:
{level}

Student existing knowledge:
{knowledge}

Student question:
{question}

Instructions:
- Explain step by step.
- Use simple language.
- Give a practical example.
- If appropriate, provide a simple code example.
- Make the explanation suitable for the student's level.
"""

        with st.spinner(
            "🤖 AI Tutor is thinking..."
        ):

            try:

                answer = generate_response(
                    tutor_prompt
                )

                st.success(
                    "✅ AI Tutor Response"
                )

                st.divider()

                st.markdown(answer)

            except Exception as e:

                st.error(
                    f"❌ Error: {e}"
                )


# ==========================================
# MCQ QUIZ
# ==========================================

st.divider()

st.header("📝 AI Generated MCQ Quiz")

st.write(
    "Test your knowledge with 5 personalized multiple-choice questions."
)


# ==========================================
# INITIALIZE SESSION STATE
# ==========================================

if "quiz_data" not in st.session_state:

    st.session_state.quiz_data = None


if "quiz_submitted" not in st.session_state:

    st.session_state.quiz_submitted = False


if "selected_answers" not in st.session_state:

    st.session_state.selected_answers = {}


# ==========================================
# GENERATE QUIZ
# ==========================================

if st.button("📝 Generate MCQ Quiz"):

    if not goal or not knowledge:

        st.warning(
            "⚠️ Please enter your learning goal and existing knowledge first."
        )

    else:

        quiz_prompt = create_quiz_prompt(
            goal=goal,
            level=level,
            knowledge=knowledge
        )

        with st.spinner(
            "🤖 Generating your personalized MCQ quiz..."
        ):

            try:

                quiz_text = generate_response(
                    quiz_prompt
                )

                # ----------------------------------
                # CLEAN GEMINI RESPONSE
                # ----------------------------------

                quiz_text = quiz_text.strip()

                if quiz_text.startswith("```"):

                    quiz_text = quiz_text.replace(
                        "```json",
                        ""
                    )

                    quiz_text = quiz_text.replace(
                        "```",
                        ""
                    )

                    quiz_text = quiz_text.strip()


                # ----------------------------------
                # CONVERT JSON TEXT TO PYTHON DATA
                # ----------------------------------

                quiz_data = json.loads(
                    quiz_text
                )


                # ----------------------------------
                # SAVE QUIZ
                # ----------------------------------

                st.session_state.quiz_data = quiz_data

                st.session_state.quiz_submitted = False

                st.session_state.selected_answers = {}


                st.success(
                    "✅ MCQ Quiz generated successfully!"
                )

            except json.JSONDecodeError:

                st.error(
                    "❌ The AI did not return the quiz in the correct format. "
                    "Please click Generate MCQ Quiz again."
                )

            except Exception as e:

                st.error(
                    f"❌ Error while generating quiz: {e}"
                )


# ==========================================
# DISPLAY INTERACTIVE QUIZ
# ==========================================

if st.session_state.quiz_data:

    st.divider()

    st.subheader(
        "🎯 Your 5-Question MCQ Quiz"
    )

    st.write(
        "Select one answer for each question."
    )


    # Store current answers
    current_answers = {}


    # ==========================================
    # DISPLAY QUESTIONS
    # ==========================================

    questions = st.session_state.quiz_data.get(
        "questions",
        []
    )


    for index, question_data in enumerate(
        questions
    ):

        st.markdown(
            f"### Question {index + 1}"
        )

        st.write(
            question_data["question"]
        )


        options = question_data["options"]


        selected_option = st.radio(
            "Select your answer:",
            options=list(options.keys()),
            format_func=lambda option:
                f"{option}) {options[option]}",
            key=f"question_{index}"
        )


        current_answers[index] = selected_option


        # ----------------------------------
        # SHOW RESULT AFTER SUBMISSION
        # ----------------------------------

        if st.session_state.quiz_submitted:

            correct_answer = question_data[
                "answer"
            ]


            if selected_option == correct_answer:

                st.success(
                    f"✅ Correct! Answer: {correct_answer}"
                )

            else:

                st.error(
                    f"❌ Incorrect. Correct Answer: {correct_answer}"
                )


            st.info(
                f"💡 Explanation: "
                f"{question_data['explanation']}"
            )


        st.divider()


    # ==========================================
    # SHOW ANSWERS BUTTON
    # ==========================================

    if st.button(
        "✅ Show Answers",
        type="primary"
    ):

        st.session_state.selected_answers = (
            current_answers
        )

        st.session_state.quiz_submitted = True

        st.rerun()


    # ==========================================
    # SCORE
    # ==========================================

    if st.session_state.quiz_submitted:

        score = 0

        for index, question_data in enumerate(
            questions
        ):

            user_answer = (
                st.session_state.selected_answers.get(
                    index
                )
            )

            correct_answer = question_data[
                "answer"
            ]


            if user_answer == correct_answer:

                score += 1


        total_questions = len(
            questions
        )


        st.divider()

        st.header("📊 Quiz Result")


        st.success(
            f"🎯 Your Score: {score}/{total_questions}"
        )


        # ----------------------------------
        # PERFORMANCE MESSAGE
        # ----------------------------------

        if total_questions > 0:

            percentage = (
                score / total_questions
            ) * 100


            if percentage == 100:

                st.balloons()

                st.success(
                    "🏆 Excellent! You mastered this topic."
                )

            elif percentage >= 80:

                st.success(
                    "🌟 Great job! You have a strong understanding."
                )

            elif percentage >= 60:

                st.info(
                    "👍 Good work! Review a few weak areas."
                )

            else:

                st.warning(
                    "📚 You should revise this topic and try the quiz again."
                )


# ==========================================
# FOOTER
# ==========================================

st.divider()

st.caption(
    "🎓 Personalized GenAI Learning Assistant | Powered by Gemini"
)
# ==========================================
# AI QUIZ ANALYSIS
# ==========================================

if st.session_state.quiz_submitted:

    st.divider()

    st.header("🧠 AI Quiz Analysis")

    # ------------------------------------------
    # PREPARE QUESTION DATA
    # ------------------------------------------

    question_summary = []

    for index, question_data in enumerate(questions):

        user_answer = (
            st.session_state.selected_answers.get(
                index
            )
        )

        correct_answer = question_data["answer"]

        question_summary.append(
            f"""
Question {index + 1}:
{question_data["question"]}

Correct Answer:
{correct_answer}

Student Answer:
{user_answer}
"""
        )


    question_text = "\n".join(
        question_summary
    )


    # ------------------------------------------
    # GENERATE AI ANALYSIS
    # ------------------------------------------

    if st.button("🧠 Analyze My Performance"):

        analysis_prompt = create_quiz_analysis_prompt(
            goal=goal,
            level=level,
            questions=question_text,
            user_answers=st.session_state.selected_answers,
            score=score
        )


        with st.spinner(
            "🤖 AI is analyzing your performance..."
        ):

            try:

                analysis = generate_response(
                    analysis_prompt
                )

                st.success(
                    "✅ Performance analysis completed!"
                )

                st.divider()

                st.markdown(
                    analysis
                )

            except Exception as e:

                st.error(
                    f"❌ Error while analyzing quiz: {e}"
                )
                # ==========================================
# NEXT LEARNING RECOMMENDATION
# ==========================================

if st.session_state.quiz_submitted:

    st.divider()

    st.header("🚀 Personalized Next Step")

    if st.button("🚀 Recommend My Next Topic"):

        weak_topics = []

        for index, question_data in enumerate(questions):

            user_answer = (
                st.session_state.selected_answers.get(index)
            )

            correct_answer = question_data["answer"]

            if user_answer != correct_answer:

                weak_topics.append(
                    question_data["question"]
                )

        if not weak_topics:

            weak_topics_text = "No major weak areas detected."

        else:

            weak_topics_text = "\n".join(
                weak_topics
            )


        next_topic_prompt = create_next_topic_prompt(
            goal=goal,
            level=level,
            score=score,
            weak_areas=weak_topics_text,
            current_topic=goal
        )


        with st.spinner(
            "🤖 Finding your best next learning topic..."
        ):

            try:

                recommendation = generate_response(
                    next_topic_prompt
                )

                st.success(
                    "✅ Your next learning step is ready!"
                )

                st.markdown(
                    recommendation
                )

            except Exception as e:

                st.error(
                    f"❌ Error: {e}"
                )
                # ==========================================
# LEARNING PROGRESS DASHBOARD
# ==========================================

if st.session_state.quiz_submitted:

    st.divider()

    st.header("📊 Learning Progress Dashboard")

    total_questions = len(questions)

    correct_answers = 0

    for index, question_data in enumerate(questions):

        user_answer = (
            st.session_state.selected_answers.get(index)
        )

        correct_answer = question_data["answer"]

        if user_answer == correct_answer:
            correct_answers += 1


    wrong_answers = total_questions - correct_answers

    percentage = (
        correct_answers / total_questions
    ) * 100


    # ------------------------------------------
    # PERFORMANCE LEVEL
    # ------------------------------------------

    if percentage >= 80:

        performance = "Excellent 🏆"

    elif percentage >= 60:

        performance = "Good 👍"

    elif percentage >= 40:

        performance = "Needs Improvement 📚"

    else:

        performance = "Needs Revision 🔄"


    # ------------------------------------------
    # DASHBOARD COLUMNS
    # ------------------------------------------

    col1, col2, col3, col4 = st.columns(4)


    with col1:

        st.metric(
            "🎯 Score",
            f"{correct_answers}/{total_questions}"
        )


    with col2:

        st.metric(
            "📈 Percentage",
            f"{percentage:.0f}%"
        )


    with col3:

        st.metric(
            "✅ Correct",
            correct_answers
        )


    with col4:

        st.metric(
            "❌ Wrong",
            wrong_answers
        )


    # ------------------------------------------
    # PERFORMANCE
    # ------------------------------------------

    st.subheader("🏅 Performance")

    st.info(
        f"Your current performance level: **{performance}**"
    )


    # ------------------------------------------
    # PROGRESS BAR
    # ------------------------------------------

    st.subheader("📈 Learning Progress")

    st.progress(
        int(percentage)
    )


    # ------------------------------------------
    # LEARNING STATUS
    # ------------------------------------------

    if percentage >= 80:

        st.success(
            "🎉 You are ready to move to the next topic!"
        )

    elif percentage >= 60:

        st.info(
            "👍 You have a good foundation. "
            "Revise your weak areas and continue."
        )

    else:

        st.warning(
            "📚 Spend some more time revising the current topic "
            "before moving forward."
        )
        from prompts import (
    create_learning_prompt,
    create_quiz_prompt,
    create_quiz_analysis_prompt,
    create_next_topic_prompt,
    create_adaptive_learning_prompt
)
        # ==============================
# LEARNING PROGRESS & STREAK
# ==============================

if st.session_state.quiz_submitted:

    st.divider()
    st.header("📈 Learning Progress")

    # Calculate progress
    total_questions = len(questions)
    correct_answers = score
    wrong_answers = total_questions - correct_answers

    percentage = (correct_answers / total_questions) * 100

    # Progress metrics
    col1, col2, col3, col4 = st.columns(4)

    with col1:
        st.metric(
            "🎯 Quiz Score",
            f"{score}/{total_questions}"
        )

    with col2:
        st.metric(
            "📊 Accuracy",
            f"{percentage:.0f}%"
        )

    with col3:
        st.metric(
            "✅ Correct",
            correct_answers
        )

    with col4:
        st.metric(
            "❌ Wrong",
            wrong_answers
        )

    # Progress bar
    st.subheader("📚 Learning Progress")

    st.progress(int(percentage))

    if percentage >= 80:
        st.success("🏆 Excellent! You are ready for the next topic.")

    elif percentage >= 60:
        st.info("👍 Good progress! Practice the weak areas once more.")

    else:
        st.warning(
            "📖 Keep practicing. Revise the weak areas before moving ahead."
        )

    # Learning status
    st.subheader("🔥 Learning Status")

    if percentage >= 80:
        st.write("🌟 Advanced Progress")

    elif percentage >= 60:
        st.write("🚀 Intermediate Progress")

    else:
        st.write("🌱 Beginner Progress")
        # ==============================
# STUDENT LEARNING REPORT
# ==============================

if st.session_state.quiz_submitted:

    st.divider()
    st.header("📄 Student Learning Report")

    report = f"""
PERSONALIZED GENAI LEARNING ASSISTANT
=====================================

STUDENT PROFILE
---------------

Name: {name}
Learning Goal: {goal}
Level: {level}
Current Knowledge: {knowledge}
Study Time: {study_time}

QUIZ PERFORMANCE
----------------

Score: {score}/{total_questions}
Accuracy: {percentage:.0f}%
Correct Answers: {correct_answers}
Wrong Answers: {wrong_answers}

LEARNING STATUS
---------------

"""

    if percentage >= 80:
        report += "Excellent Progress\n"

    elif percentage >= 60:
        report += "Good Progress\n"

    else:
        report += "Needs More Practice\n"

    report += """

RECOMMENDATION
--------------

Continue practicing the weak areas identified by the AI
and follow the adaptive learning recommendation.

=====================================
Generated by Personalized GenAI Learning Assistant
"""

    st.download_button(
        label="📥 Download Learning Report",
        data=report,
        file_name="student_learning_report.txt",
        mime="text/plain"
    )

    st.success("✅ Your learning report is ready!")