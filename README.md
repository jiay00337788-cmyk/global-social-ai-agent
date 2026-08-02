# Global Social AI Agent

A Streamlit-based AI agent demo for analyzing overseas social media accounts.

## V1 Goal

V1 upgrades the starter demo into an **Overseas Social Media Account Analysis AI Agent**. The app collects structured account-analysis inputs and generates a JSON Schema that can be used by an AI backend to produce consistent strategy reports.

## Features

- Streamlit interface for social account analysis
- Platform selector for Instagram, TikTok, YouTube, and X
- Inputs for account URL, target market, and analysis goal
- JSON Schema output for downstream AI model integration
- Analysis sections for:
  - Account positioning
  - Core user persona
  - Content type analysis
  - Visual style analysis
  - Viral content reasons
  - Operation strategy recommendations
  - Replicable learning value score
- Environment-based configuration for future OpenAI API integration
- Lightweight Python dependencies

## Getting Started

1. Create and activate a virtual environment:

   ```bash
   python -m venv .venv
   source .venv/bin/activate
   ```

2. Install dependencies:

   ```bash
   pip install -r requirements.txt
   ```

3. Copy the example environment file and fill in your values:

   ```bash
   cp .env.example .env
   ```

4. Run the app:

   ```bash
   streamlit run app/streamlit_app.py
   ```

## How to Use

1. Select the social media platform: Instagram, TikTok, YouTube, or X.
2. Paste the account link you want to analyze.
3. Describe the target market, such as `US Gen Z skincare buyers` or `European B2B SaaS decision makers`.
4. Describe the analysis goal, such as benchmarking content strategy or evaluating whether the account is worth learning from.
5. Click **Generate JSON Analysis Brief**.
6. Use the generated JSON Schema and prompt template as the contract for an AI backend response.

## JSON Output Contract

The V1 app keeps model output structured as JSON. The generated schema includes these top-level fields:

```json
{
  "platform": "Instagram|TikTok|YouTube|X",
  "account_url": "https://...",
  "target_market": "",
  "analysis_goal": "",
  "account_positioning": {},
  "core_user_persona": {},
  "content_type_analysis": [],
  "visual_style_analysis": {},
  "viral_content_reasons": [],
  "operation_strategy_recommendations": [],
  "replicable_learning_value_score": {}
}
```

## Project Structure

```text
.
├── app/
│   └── streamlit_app.py
├── .env.example
├── .gitignore
├── README.md
└── requirements.txt
```
