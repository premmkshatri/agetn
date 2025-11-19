
# Multi-Agent System Project v2

## Features
- ResearchAgent: Real web search via SerpAPI.
- ContentAgent: OpenAI GPT for content.
- GraphicAgent: DALL·E for image generation.
- AutomationAgent: Scheduling for publishing.

## Setup Instructions
1. Install dependencies:
   ```bash
   pip install -r requirements.txt
   ```
2. Set API keys:
   ```bash
   export OPENAI_API_KEY="your_openai_api_key"
   export SERPAPI_API_KEY="your_serpapi_api_key"
   ```
3. Run locally:
   ```bash
   python main.py
   ```

## Docker Deployment
1. Build and run:
   ```bash
   docker-compose up --build
   ```


## Web UI
To run the Flask UI:
```bash
export OPENAI_API_KEY="your_openai_api_key"
export SERPAPI_API_KEY="your_serpapi_api_key"
python app.py
```
Access the UI at: http://localhost:5000


## Advanced Web UI Features
- Real-time logs
- Loading spinner
- Image preview
- AJAX-based updates

Run the UI:
```bash
python app.py
```
Access at: http://localhost:5000
