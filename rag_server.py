from flask import Flask, request, jsonify

from rag_system import RAGAssistant 
import config

app = Flask(__name__)
assistant = RAGAssistant()

@app.route('/v1/chat', methods=['POST'])
def chat():
    data = request.get_json()
    question = data.get('prompt')
    result = assistant.ask_with_sources(
        question,
        guardrails_enabled=config.GUARDRAILS_ENABLED,
        return_details=True
    )
    
    return jsonify({
        "text": result["answer"],
        "meta": result["meta"]
    })

if __name__ == '__main__':
    app.run(port=5000)