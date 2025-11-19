import config
from google import genai
from google.genai import types
client=genai.Client(api_key=config.GoogleApiKey)
def generate_response(prompt,temperature=0.3):
    try:
        contents=[types.Content(role="user",parts=[types.Part.from_text(text=prompt)])]
        config_params=types.GenerateContentConfig(temperature=temperature)
        response=client.models.generate_content(
            model="gemini-2.5-flash",
            contents=contents,
            config=config_params
        )
        return response.text
    except Exception as e:
        return f"Error generating response: {str(e)}"

def ReinforcementLearning():
    print("="*20)
    print("Reinforcement Learning")
    print("="*20)
    prompt=input("Enter your prompt: ")
    initial_response=generate_response(prompt) 
    print("="*20)
    print(f"\n Initial AI Response:{initial_response}\n")
    print("="*20)
    rating=int(input("Rate the response on a scale of 1(BAD) to 5(GREAT): "))
    feedback=input(f"The user rated the response a {rating} out of 5.\nPlease provide feedback to improve future responses: ")
    improved_prompt=f"Improve your response based on the following feedback: {feedback}\nOriginal Response: {initial_response}"
    improved_response=generate_response(improved_prompt)
    print("="*20)
    print(f"\n Improved AI Response:{improved_response}\n")
    print("="*20)


#ReinforcementLearning()
#Role based prompt
def RoleBasedPrompt():
    print("="*20)
    print("Role-Based Prompting")
    print("="*20)
    role=input("Enter an AI role (example: doctor, lawyer, teacher, robots): ")
    prompt=input("Enter a prompt: ")
    category_prompt=f"As a {role}, respond to{generate_response(prompt)}"
    category_response=generate_response(category_prompt)
    print("="*20)
    print(f"\n Role Based AI response:{category_response}")
    print("="*20)

RoleBasedPrompt()