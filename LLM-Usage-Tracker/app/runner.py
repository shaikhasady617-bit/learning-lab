from app.config import AppConfig, TokenUsage
from app.db import init_db, insert_usage_log
from langchain_google_genai import ChatGoogleGenerativeAI


def run_test_prompts(prompts: list[str]) -> None:
  config = AppConfig()
  init_db(config.database_url)

  llm = ChatGoogleGenerativeAI(
      model=config.model_name,
      temperature=config.temperature,
      google_api_key=config.api_key,  
  )

  for prompt in prompts:
    response = llm.invoke(prompt)
    usage = response.usage_metadata or {}

    log_entry = TokenUsage(
        model=config.model_name,
        prompt=prompt,
        input_tokens=usage.get("input_tokens", 0),
        output_tokens=usage.get("output_tokens", 0),
        total_tokens=usage.get("total_tokens", 0),
        response=str(response.content),
    )

    insert_usage_log(config.database_url, log_entry)
    print(
        f"Prompt: {prompt}\n"
        f"Response: {response.content}\n"
        f"Usage: {usage}\n"
        "Logged to database.\n"
    )


if __name__ == "__main__":
  test_prompts = [
      "Write a short poem about the beauty of nature.",
      "Explain the concept of quantum computing in simple terms.",
      "What are the benefits of meditation for mental health?",
      "Provide a brief summary of the book 'To Kill a Mockingbird'.",
      "Generate a creative story about a time-traveling detective.",
  ]

  run_test_prompts(test_prompts)
