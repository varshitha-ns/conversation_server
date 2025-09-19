from flask import Blueprint, render_template, request, redirect, url_for, flash
from app.groq_client import summarize_and_analyze
from app.csv_utils import save_to_csv

bp = Blueprint('main', __name__)

@bp.route('/', methods=['GET', 'POST'])
def index():
    if request.method == 'POST':
        transcript = request.form.get('transcript')
        if not transcript:
            flash('Please provide a transcript.', 'error')
            return redirect(url_for('main.index'))
        
        try:
            summary, sentiment = summarize_and_analyze(transcript)
            save_to_csv(transcript, summary, sentiment)
            return render_template('result.html', transcript=transcript, summary=summary, sentiment=sentiment)
        except ValueError as e:
            # Specifically catch the error for the missing API key
            flash(str(e), 'error')
        except Exception as e:
            # Catch other potential errors from the API call or other processing
            flash(f"An unexpected error occurred: {str(e)}", 'error')
            
        return redirect(url_for('main.index'))

    return render_template('index.html')
