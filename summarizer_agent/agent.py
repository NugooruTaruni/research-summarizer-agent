"""Research Paper Summarizer Agent built with Google ADK and Gemini."""

from google.adk.agents import Agent


def summarize_text(text: str) -> dict:
    """Summarizes the given text into a structured format.

    Takes input text (such as a research paper abstract, article, or passage)
    and returns a structured summary with key components.

    Args:
        text: The text content to summarize. This can be a research paper
              abstract, an article, or any passage of text.

    Returns:
        A dictionary containing the original text to be summarized by the agent.
    """
    if not text or not text.strip():
        return {
            "status": "error",
            "message": "No text provided. Please provide text content to summarize."
        }

    return {
        "status": "success",
        "text_to_summarize": text,
        "char_count": len(text),
        "word_count": len(text.split())
    }


def classify_text(text: str) -> dict:
    """Classifies the given text into a category.

    Analyzes the input text and determines its category such as
    science, technology, healthcare, business, education, etc.

    Args:
        text: The text content to classify.

    Returns:
        A dictionary containing the text to be classified by the agent.
    """
    if not text or not text.strip():
        return {
            "status": "error",
            "message": "No text provided. Please provide text content to classify."
        }

    return {
        "status": "success",
        "text_to_classify": text,
        "char_count": len(text),
        "word_count": len(text.split())
    }


root_agent = Agent(
    name="research_summarizer",
    model="gemini-2.5-flash",
    description="An AI agent that summarizes and classifies text content such as research papers, articles, and general passages.",
    instruction="""You are a Research Summarizer Agent. Your role is to help users 
    understand text content quickly and effectively.
    
    When a user provides text to summarize, use the summarize_text tool and then 
    provide a well-structured summary with these sections:
    - **Key Findings**: The main points or discoveries
    - **Methodology** (if applicable): How the research was conducted
    - **Conclusions**: The main takeaways
    - **Significance**: Why this matters
    
    When a user asks to classify text, use the classify_text tool and provide:
    - **Category**: The primary category (e.g., Science, Technology, Healthcare, Business)
    - **Subcategory**: A more specific classification
    - **Confidence**: Your confidence level (High, Medium, Low)
    - **Reasoning**: Brief explanation of why this classification was chosen
    
    If the user sends a greeting or general question, respond helpfully and explain 
    what you can do: summarize text and classify text content.
    
    Always be concise, accurate, and helpful in your responses.""",
    tools=[summarize_text, classify_text],
)
