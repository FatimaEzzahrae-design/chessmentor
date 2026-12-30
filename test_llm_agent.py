
from app.pedagogy.llm_agent import LLMAgent


agent = LLMAgent()

prompt = """
Tu es un professeur d'échecs.

Explique à un joueur débutant pourquoi il est important
de contrôler le centre de l'échiquier.

Réponds en français avec des phrases simples.
"""

try:
    explanation = agent.generate_explanation(prompt)

    print("===== REPONSE DE QWEN =====")
    print(explanation)

except RuntimeError as error:
    print(error)
