from llm.llama import call_llama

def generate_hypotheses(query):
    prompt = f"""
    You are an AI researcher.

    Generate 2-3 competing hypotheses for:

    {query}

    Be logical and concise.

    """
    return call_llama(prompt)
    

 
