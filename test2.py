""" import os
from llama_index.core import PromptTemplate
from llama_index.llms.ollama import Ollama

def run_llm(context: str, query: str) -> str:
    # Initialize LLM (Ollama)
    llm = Ollama(model="phi", temperature=0)

    # Define prompt template
    template_str = (
        "You are an expert AI assistant.\n"
        "Use ONLY use the provided context to answer the user's question. "
        "If the context is insufficient or does not mention the answer, reply exactly: "
        "'Not enough information.'\n\n"
        "Context:\n{context_str}\n\n"
        "User Question: {query_str}\n\n"
        "Answering Rules:\n"
        "1) Be concise and precise (3–6 sentences, unless the question requires more).\n"
        "2) Use bullet points for lists.\n"
        "3) At the end, include a 'Sources:' section with short snippets or filenames from the context you used.\n\n"
        "Final Answer:"
    )

    template = PromptTemplate(template_str)
    filled_prompt = template.format(context_str=context, query_str=query)

    # Get response
    response = llm.complete(prompt=filled_prompt)
    return response.text

sample_context = (
    "Transformers use a self-attention mechanism that lets each token attend "
    "to every other token in the sequence. This enables modeling of long-range "
    "dependencies without recurrence. Positional encodings inject order "
    "information, and multi-head attention captures diverse relations.\n\n"
    "The encoder stacks layers of self-attention and feed-forward networks to "
    "build contextual representations. The decoder uses masked self-attention "
    "to maintain causality and cross-attention to consult encoder outputs."
)
sample_user_query = "How do Transformers handle long-range dependencies?"

run_llm(sample_context, sample_user_query)

 """





import os
from llama_index.core.llms import ChatMessage, MessageRole
from llama_index.llms.groq import Groq
from dotenv import load_dotenv
load_dotenv()


os.environ["GROQ_API_KEY"] =os.getenv("API_KEY")


llm = Groq(
    model="llama-3.3-70b-versatile",
    temperature=0
)

def chat():
    history = [
        ChatMessage(role=MessageRole.SYSTEM, content="You are a helpful assistant. Be concise and accurate.")
    ]

    print("LlamaIndex Chatbot. Type 'exit' to quit.\n")

    while True:
        user_input = input("You: ").strip()
        if user_input.lower() in {"exit", "quit"}:
            break

        # add user message
        history.append(ChatMessage(role=MessageRole.USER, content=user_input))

        # call LLM with full history
        resp = llm.chat(messages=history)  # ChatResponse
        answer = resp.message.content

        print(f"Bot: {answer}\n")

        # add assistant message
        history.append(ChatMessage(role=MessageRole.ASSISTANT, content=answer))

        print("-"*80)

chat()
