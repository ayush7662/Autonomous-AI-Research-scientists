from llm.llama import call_llama

def improve(answer, critique):
    prompt = f"""
    Improve this answer:
    
    Answer:
    {answer}


    critique:
    {critique}
    
    Add clarity, depth, and fix issues.
    """

    return call_llama(prompt)