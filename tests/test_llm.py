
from llm.generator import LLMGenerator

llm = LLMGenerator()

context = """
Nimbus Retail Refund Policy:
Customers may request a refund within 14 days
of delivery. Products must be unused and in
original packaging.
"""

question = "How many days do customers have to request a refund?"

answer = llm.generate_answer(question, context)

print("\nQUESTION:", question)
print("\nGENERATED ANSWER:", answer)
