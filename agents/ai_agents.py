from langchain_community.chat_models import ChatOpenAI
from langchain_core.messages import SystemMessage, HumanMessage, AIMessage
from agents.llm_provider import get_llm
from agents.tools import get_tools

def get_response_from_agent(llm_id, query, allow_search, system_prompt, provider):
    # Obține modelul de limbaj (ChatOpenAI)
    llm = get_llm(provider="OpenAI", model="gpt-4o-mini")

    # Construirea istoricului conversației
    messages = [
        SystemMessage(content=system_prompt),
        HumanMessage(content=query[-1] if isinstance(query, list) else query)
    ]

    # Folosește ChatOpenAI pentru a obține un răspuns
    response = llm.invoke(messages)

    # Extrage și returnează răspunsul
    if isinstance(response, dict) and "output" in response:
        return response["output"]
    elif hasattr(response, 'content'):
        return response.content
    else:
        return str(response) if response else "I'm sorry, I couldn't generate a response."
