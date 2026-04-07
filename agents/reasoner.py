from llm.llama import call_llama

def reason(query, hypothesis, content):
    prompt = f"""
    question: {query}

    Hypotheses:
     {hypothesis}
    
    Evidence:
    {content} 
    
    Compare hypotheses and provide a structured answer with reasoning.
    Add citations like [1], [2].
    """

    return call_llama(prompt)