from flask import Blueprint, render_template,flash, redirect, url_for, session
from app import form
import random


main_bp=Blueprint('main', __name__)

@main_bp.route('/', methods=['POST','GET'])
def home():
    data_form=form.data_Form()
    word=["apple", "house", "table", "light", "smile"]
    if data_form.validate_on_submit():
        guess=data_form.password.data
        
        if 'word' not in session:
            session['word']=random.choice(word).lower()
        set_word=session['word']
        print(set_word)
        if guess == set_word:
            flash(f'✅ Correct! You guessed the word: {guess}', "success")
            session.pop('word')
            return redirect(url_for('main.home'))
        else:
            hint = ""
            for i in range(len(set_word)):
                if i < len(guess) and guess[i].lower() == set_word[i].lower():
                    hint += guess[i]
                else:
                     hint += " _ "
            flash(f"Incorrect. Hint: {hint}", "info")
            return redirect(url_for('main.home')) 
          
        
    return render_template('index.html', form=data_form)