
from agents.research_agent import ResearchAgent
from agents.content_agent import ContentAgent
from agents.graphic_agent import GraphicAgent
from agents.automation_agent import AutomationAgent

query = "Latest AI trends in 2025"
research_agent = ResearchAgent()
content_agent = ContentAgent()
graphic_agent = GraphicAgent()
automation_agent = AutomationAgent()

research_output = research_agent.perform_task(query)
content_output = content_agent.perform_task(research_output)
graphic_output = graphic_agent.perform_task(content_output)
automation_output = automation_agent.perform_task(content_output, graphic_output)

print("
=== Workflow Results ===")
print(f"Research Output: {research_output}")
print(f"Content Output: {content_output[:500]}...")
print(f"Graphic Output: {graphic_output}")
print(f"Automation Output: {automation_output}")
