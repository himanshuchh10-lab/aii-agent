from flask import Flask, request, jsonify, render_template
import os

app = Flask(__name__, template_folder='templates')

def dance_ai(user_input):
    user_input = user_input.lower()

    if "hip hop" in user_input:
        return "Hip hop is all about groove, freestyle, and confidence 💃🔥"

    elif "classical" in user_input:
        return "Classical dance focuses on grace, expressions, and strong basics."

    elif "practice" in user_input:
        return "Practice daily for at least 30–60 minutes. Consistency is key!"

    elif "beginner" in user_input:
        return "Yes! Beginners can start anytime. Just bring passion and discipline."

    elif "age" in user_input:
        return "There is no age limit for dance. If you can move, you can dance!"

    elif "fees" in user_input or "fee" in user_input:
        return "Fees depend on the dance style and batch. Please contact the dance academy."

    elif "timing" in user_input:
        return "Dance classes are usually held in morning and evening batches."

    elif "style" in user_input:
        return "Popular styles include Hip Hop, Bollywood, Contemporary, and Classical."

    elif "niche" in user_input:
        return "Dance niches include Street Jazz, Lyrical, K-pop, Salsa, Belly Dance, and Tap. Find your passion!"

    elif "flexibility" in user_input or "stretch" in user_input:
        return "Stretching for 10–15 minutes daily improves flexibility. Focus on hamstrings, hip flexors, and shoulders!"

    elif "nutrition" in user_input or "diet" in user_input:
        return "Dancers need protein, carbs, and hydration. Eat balanced meals 2 hours before dancing."

    elif "injury" in user_input or "pain" in user_input:
        return "Common injuries: sprains, strains, and tendinitis. Warm up, cool down, and rest when needed!"

    elif "choreography" in user_input or "choreograph" in user_input:
        return "Choreography is the art of creating dance sequences. Start with simple moves and build combinations!"

    elif "performance" in user_input or "show" in user_input or "perform" in user_input:
        return "Performances build confidence! Practice on stage to overcome nervousness and shine! 🌟"

    elif "strength" in user_input:
        return "Build strength with core exercises, planks, and squats. Strong legs and core are essential for dancers!"

    elif "hello" in user_input or "hi" in user_input:
        return "Hello! I'm your Dance AI Assistant 🕺 Ask me anything about dance!"

    else:
        return "I can help with dance styles, practice tips, beginners guidance, flexibility, nutrition, and more!"

@app.route('/', methods=['GET'])
def home():
    return render_template('index.html')

@app.route('/chat', methods=['POST'])
def chat():
    data = request.json
    user_message = data.get('message', '')
    
    if not user_message:
        return jsonify({"error": "Please provide a message"}), 400
    
    response = dance_ai(user_message)
    return jsonify({"user": user_message, "assistant": response})

if __name__ == '__main__':
    port = int(os.environ.get('PORT', 5000))
    app.run(host='0.0.0.0', port=port)
