from llm.llama import call_llama

def critique(answer):
    prompt= f""" 
    Critically analyze this answer:
    
    {answer}
    
    Find:
    -missing info
    -weak reasoning
    -hallucinations
    """

    return call_llama(prompt)