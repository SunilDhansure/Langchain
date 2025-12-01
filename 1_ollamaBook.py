# pip install ollama
# ollama list
# ollama pull gemma3:4b
# ollama rm <mod_name>

# ------------------------------------- OLLAMA ---------------------------------------------

import ollama

response = ollama.chat(model = 'gemma3:4b', messages = [{
    'role' : 'user',
    'content' : 'What is LLM?'
}])

print(response.message.content)