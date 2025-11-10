from openai import OpenAI
from secret_key import openapi_key
 
client = OpenAI(api_key=openapi_key)

def extract_financial_data(text):
    prompt = get_prompt_financial() + text + "\n==========\n"
    
    response = client.chat.completions.create(
        model="gpt-4.1-mini",
        messages=[
            {"role": "system", "content": "You are a financial data extraction assistant."},
            {"role": "user", "content": prompt}
        ]
    )
    content = response.choices[0].message.content
    print(content)

def get_prompt_financial():
    return '''Please retrieve comapny name, revenue , net income and earnings per share (a.k.a. EPS) from the following news article . 
    if you can't find the information form this article then return "". Do not make things up.
    Then retrieve a stock symbol corresponding to that company . From this you can use your general knowledge 
    (it doesn't have to be from t his article). 
    Always return your response as a valid JSON string . The format of that string should be this,
    {
        "company_name": "Walmart",
        "Stock Symbol": "WMT",
        "Revenue": "12.34 million",
        "Net Income": "34.78 million",
        "EPS": "2.1 $"
    }
    News Artcle:
    ===========
    
    '''
  
if __name__ == "__main__":
    text = '''Meta Platforms reported second-quarter earnings that surpassed expectations as
advertising revenue rebounded and costs were reduced. Revenue came in at $39.1 billion, a 16% increase
from a year earlier and higher than the $36.5 billion forecast. Net income surged to $11.6 billion,
or $4.78 per share, compared to $7.8 billion, or $2.98 per share, last year.
CEO Mark Zuckerberg said Meta’s focus on efficiency and AI-driven ad tools had improved profitability.
The company also announced plans to increase investment in its Reality Labs division.'''
    extract_financial_data(text)