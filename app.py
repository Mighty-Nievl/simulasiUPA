from flask import Flask, jsonify, request, render_template
from flask_cors import CORS
import json
import os

app = Flask(__name__)
CORS(app)

# Load questions
with open('bank_soal.json', 'r', encoding='utf-8') as f:
    ALL_QUESTIONS = json.load(f)

# User progress storage (in production, use database)
user_progress = {
    'current_session': 1,
    'completed_sessions': []
}

@app.route('/')
def index():
    """Main SPA - Single Page Application"""
    return render_template('index.html')

# Alternative template routes (for reference, not actively used)
@app.route('/main')
def main_page():
    """Alternative main page template"""
    return render_template('main_page.html')

@app.route('/exam')
@app.route('/exam/<int:session_id>')
def exam_page(session_id=None):
    """Alternative exam page template"""
    return render_template('question_page.html', session_id=session_id)

@app.route('/result')
@app.route('/result/<int:session_id>')
def result_page(session_id=None):
    """Alternative result page template"""
    return render_template('result_page.html', session_id=session_id)

@app.route('/api/session/<int:session_id>', methods=['GET'])
def get_session(session_id):
    """Get 10 questions for a specific session"""
    if session_id < 1 or session_id > 20:
        return jsonify({'error': 'Invalid session'}), 400
    
    # Check if user can access this session
    if session_id > user_progress['current_session']:
        return jsonify({'error': 'Session locked'}), 403
    
    start_idx = (session_id - 1) * 10
    end_idx = start_idx + 10
    session_questions = ALL_QUESTIONS[start_idx:end_idx]
    
    # Remove correct answers from response
    questions_without_answers = []
    for q in session_questions:
        q_copy = q.copy()
        q_copy.pop('kunci_jawaban', None)
        questions_without_answers.append(q_copy)
    
    return jsonify({
        'session_id': session_id,
        'questions': questions_without_answers,
        'total_sessions': 20
    })

@app.route('/api/submit', methods=['POST'])
def submit_answers():
    """Submit answers and validate"""
    data = request.json
    session_id = data.get('session_id')
    answers = data.get('answers')  # {id_soal: answer}
    
    if not session_id or not answers:
        return jsonify({'error': 'Missing data'}), 400
    
    # Get correct answers for this session
    start_idx = (session_id - 1) * 10
    end_idx = start_idx + 10
    session_questions = ALL_QUESTIONS[start_idx:end_idx]
    
    # Validate answers
    results = []
    correct_count = 0
    
    for q in session_questions:
        user_answer = answers.get(str(q['id_soal']))
        is_correct = user_answer == q['kunci_jawaban']
        
        if is_correct:
            correct_count += 1
        
        results.append({
            'id_soal': q['id_soal'],
            'correct': is_correct,
            'user_answer': user_answer,
            'correct_answer': q['kunci_jawaban']
        })
    
    # Check if 100% correct
    passed = correct_count == 10
    
    if passed and session_id not in user_progress['completed_sessions']:
        user_progress['completed_sessions'].append(session_id)
        if session_id == user_progress['current_session'] and session_id < 20:
            user_progress['current_session'] += 1
    
    return jsonify({
        'passed': passed,
        'score': correct_count,
        'total': 10,
        'results': results,
        'next_session': user_progress['current_session'] if passed else session_id
    })

@app.route('/api/progress', methods=['GET'])
def get_progress():
    """Get user progress"""
    return jsonify(user_progress)

@app.route('/api/reset', methods=['POST'])
def reset_progress():
    """Reset user progress"""
    global user_progress
    user_progress = {
        'current_session': 1,
        'completed_sessions': []
    }
    return jsonify({'message': 'Progress reset'})

if __name__ == '__main__':
    app.run(debug=True, port=5000)
