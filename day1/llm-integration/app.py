from dotenv import load_dotenv
from groq import Groq
import os 

load_dotenv()

client = Groq(api_key=os.getenv("GROQ_API_KEY"))

"""real_rate_data='''
BankEase Fixed Deposit Rates (updated 1 May 2025)

- 1 year FD: 7.50% per annum  
- 2 year FD: 7.75% per annum  
- 3 year FD: 8.00% per annum  

Source: BankEase Rate Card v12
'''"""
System_msg=f'''act as a human being and ans to the user_msg
'''


user_msg='whats the emotions can u explain to me?'
response = client.chat.completions.create(
    model="llama-3.3-70b-versatile",
    messages=[
        {
            'role': 'system', 
            'content': System_msg
        },
        {
            "role": "user",
             "content": user_msg
    }
    ], 
    stream=True,
    temperature=0
)
for chunk in response:
    if chunk.choices[0].delta.content:
        print(chunk.choices[0].delta.content, end='', flush=True) 
#print(response.choices[0].message.content)

