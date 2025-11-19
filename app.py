
from flask import Flask, render_template, request, jsonify
import threading
from agents.research_agent import ResearchAgent
from agents.content_agent import ContentAgent
from agents.graphic_agent import GraphicAgent
from agents.automation_agent import AutomationAgent

app = Flask(__name__)
workflow_result = {}
logs = []

def log(message):
    logs.append(message)

def run_workflow(query):
    global workflow_result
    logs.clear()
    log("Starting workflow...")
    research_agent = ResearchAgent()
    content_agent = ContentAgent()
    graphic_agent = GraphicAgent()
    automation_agent = AutomationAgent()

    research_output = research_agent.perform_task(query)
    log(f"Research completed: {research_output[:100]}...")

    content_output = content_agent.perform_task(research_output)
    log("Content generation completed.")

    graphic_output = graphic_agent.perform_task(content_output)
    log("Graphic generation completed.")

    automation_output = automation_agent.perform_task(content_output, graphic_output)
    log("Automation scheduled.")

    workflow_result = {
        'research': research_output,
        'content': content_output,
        'graphic': graphic_output,
        'automation': automation_output
    }

@app.route('/')
def index():
    return render_template('index.html')

@app.route('/start', methods=['POST'])
def start():
    query = request.form.get('query')
    thread = threading.Thread(target=run_workflow, args=(query,))
    thread.start()
    return jsonify({"status": "Workflow started"})

@app.route('/status')
def status():
    return jsonify({"logs": logs, "result": workflow_result})

if __name__ == '__main__':
    app.run(host='0.0.0.0', port=5000)
