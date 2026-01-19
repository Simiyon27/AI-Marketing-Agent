import os
from openai import OpenAI
from dotenv import load_dotenv

# Load environment variables
load_dotenv()

class MarketingAgent:
    def __init__(self, project_name, description, audience, unique_selling_point):
        self.project_name = project_name
        self.description = description
        self.audience = audience
        self.usp = unique_selling_point
        
        # We initialize the client inside the class now to prevent startup crashes
        api_key = os.getenv("OPENAI_API_KEY")
        if api_key:
            self.client = OpenAI(api_key=api_key)
        else:
            self.client = None

    def get_completion(self, prompt, model="gpt-4o"):
        """Helper function to call OpenAI API"""
        if not self.client:
            return "Error: OpenAI API Key is missing. Please check your .env file."
            
        try:
            response = self.client.chat.completions.create(
                model=model,
                messages=[
                    {"role": "system", "content": "You are 'MarketMaster', a world-class CMO with expertise in growth hacking, copywriting, and strategy. You are concise, data-driven, and harsh but constructive."},
                    {"role": "user", "content": prompt}
                ],
                temperature=0.7
            )
            return response.choices[0].message.content
        except Exception as e:
            return f"Error talking to OpenAI: {str(e)}"

    def analyze_strategy(self):
        prompt = f"""
        Analyze the following project:
        Project: {self.project_name}
        Description: {self.description}
        Audience: {self.audience}
        USP: {self.usp}

        Please provide a Strategy Analysis:
        1. Critique the Value Proposition (Rate 1-10 and explain why).
        2. Define the 'Job to be Done' for the customer.
        3. Identify 3 'Blue Ocean' marketing angles competitors are missing.
        """
        return self.get_completion(prompt)

    def generate_copy(self):
        prompt = f"""
        For the project '{self.project_name}', write the following high-conversion assets:
        1. A Landing Page H1 Headline (Punchy, under 10 words).
        2. A Sub-headline (Explaining the 'How' and benefit).
        3. A 'Hero Section' Call to Action (CTA) button text.
        4. One Viral Tweet/X Thread hook (A controversial or high-value statement).
        """
        return self.get_completion(prompt)

    def create_calendar(self):
        prompt = f"""
        Create a 5-Day Launch Content Calendar for '{self.project_name}' targeting {self.audience}.
        Format as a table: [Day] | [Channel] | [Topic/Hook] | [Goal].
        """
        return self.get_completion(prompt)