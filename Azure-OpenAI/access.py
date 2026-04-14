import requests

from utils.config import Config
from utils.logger import get_logger

logger = get_logger(category="azure_openai", name="access")



class AzureOpenAIClient:
    def __init__(self):
        self.endpoint = Config.AZURE_OPENAI_ENDPOINT
        self.api_key = Config.AZURE_OPENAI_API_KEY
        self.api_version = Config.AZURE_OPENAI_API_VERSION
        self.deployment_name = Config.AZURE_OPENAI_DEPLOYMENT
    
    def call_llm(self, prompt: str, max_tokens: int = 10000) -> str:
        # Call Azure OpenAI API for completions using requests library, just for demonstration purposes and understanding the underlying API calls.
        # In production, consider using the official Azure OpenAI SDK or an alternative for better performance and error handling.

        url = f"{self.endpoint}/openai/deployments/{self.deployment_name}/chat/completions?api-version={self.api_version}"
        headers = {
            "api-key": self.api_key,
            "Content-Type": "application/json",
        }
        payload = {
            "messages": [
                {
                    "role": "user",
                    "content": prompt
                }
            ],
            "max_completion_tokens": max_tokens,
        }
        
        logger.info(f"Calling Azure OpenAI API at {url} with deployment {self.deployment_name}")
        
        response = requests.post(url, headers=headers, json=payload)
        print(f"Full API response: {response.text}")  # Debugging line to see the full response
        print(f"Full response: {response}")
        response.raise_for_status()
        
        result = response.json()
        logger.debug(f"Azure OpenAI API response: {result}")
        
        return result.get("choices", [{}])[0].get("text", "")
    
if __name__ == "__main__":
    client = AzureOpenAIClient()
    prompt = "Which model are you and what is the knowledge cutoff date?"
    response = client.call_llm(prompt)
    print(f"Response from Azure OpenAI: {response}")
    