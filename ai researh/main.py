
# LangGraph imports
from langgraph.graph import StateGraph, START, END

# State management imports
from typing import TypedDict, Annotated

# Reducer import
import operator

# LLM import
from langchain_groq import ChatGroq

# Environment variables
from dotenv import load_dotenv

# Load environment variables
load_dotenv()


llm = ChatGroq(
    model="openai/gpt-oss-120b",
    temperature=0
    
)


from typing import TypedDict, Annotated
import operator


class ResearchState(TypedDict):

    # User input
    topic: str

    # Parallel research outputs
    research_findings: Annotated[list[str], operator.add]
    trend_findings: Annotated[list[str], operator.add]
    application_findings: Annotated[list[str], operator.add]

    # Final outputs
    compiled_research: str
    final_report: str

# Node 1: Research Analyst
def research_analyst_node(state: ResearchState)-> dict:

    topic = state["topic"]

    prompt = f"""
You are a Senior Academic Research Analyst with expertise
in technology, science, business, and artificial intelligence.

Your task is to conduct comprehensive foundational research
on the following topic:

TOPIC: {topic}

RESEARCH OBJECTIVES:

1. INTRODUCTION
   - Introduce the topic clearly.
   - Explain its meaning and importance.
   - Describe why this topic matters today.

2. DEFINITION AND FUNDAMENTALS
   - Provide a clear and accurate definition.
   - Explain its fundamental principles.
   - Identify its major components and characteristics.

3. BACKGROUND AND EVOLUTION
   - Explain its origin and historical background.
   - Describe how it has evolved over time.
   - Highlight major milestones and developments.

4. TECHNICAL WORKING
   - Explain how it works step by step.
   - Describe the technologies, methods, or processes involved.
   - Explain complex concepts in understandable language.

5. KEY COMPONENTS
   - Identify the most important elements.
   - Explain the role of each component.
   - Describe how these components work together.

6. BENEFITS AND IMPORTANCE
   - Explain its major advantages.
   - Describe its importance in the relevant industry.

7. LIMITATIONS
   - Identify technical, practical, and operational limitations.
   - Explain the challenges associated with it.

OUTPUT REQUIREMENTS:

- Use professional academic language.
- Organize findings using clear headings and subheadings.
- Provide detailed explanations rather than one-line answers.
- Use examples wherever they improve understanding.
- Avoid unnecessary repetition.
- Do not invent statistics, research papers, or citations.
- Clearly identify uncertainty when information cannot be verified.

Your goal is to produce high-quality foundational research
that can be used in a comprehensive research report.
"""


    response = llm.bind(max_tokens=200).invoke(prompt)

    return {
        "research_findings": [response.content]
    }

def trend_analyst_node(state: ResearchState)-> dict:

    topic = state["topic"]


    prompt = f"""
You are a Senior Technology Trend Research Analyst.

Your responsibility is to analyze the development,
adoption, and future direction of the following topic:

TOPIC: {topic}

RESEARCH OBJECTIVES:

1. CURRENT INDUSTRY LANDSCAPE
   - Explain the current state of this technology or topic.
   - Describe its adoption across different industries.
   - Identify major areas of development.

2. EMERGING TRENDS
   - Identify important emerging trends.
   - Explain new technologies and methodologies.
   - Describe how these developments are changing the industry.

3. TECHNOLOGICAL ADVANCEMENTS
   - Analyze important technological improvements.
   - Explain how innovation is influencing performance.
   - Identify important areas of ongoing development.

4. INDUSTRY ADOPTION
   - Explain how organizations are adopting this technology.
   - Describe changes in business operations.
   - Discuss relevant industry use cases.

5. FUTURE OPPORTUNITIES
   - Identify potential future opportunities.
   - Explain possible developments over the next few years.
   - Discuss industries that may benefit from further adoption.

6. CHALLENGES AND RISKS
   - Identify barriers to adoption.
   - Explain technical, financial, ethical, and regulatory challenges.
   - Discuss potential risks.

7. FUTURE OUTLOOK
   - Summarize the likely direction of development.
   - Distinguish realistic expectations from speculation.

OUTPUT REQUIREMENTS:

- Use a professional analytical writing style.
- Organize findings into clearly defined sections.
- Explain why each trend is important.
- Distinguish established developments from predictions.
- Do not invent market statistics, dates, or company announcements.
- Do not claim information is current unless verified.
- Avoid repeating basic definitions unnecessarily.

Your goal is to produce a detailed trend analysis
for inclusion in a professional research report.
"""
    
    response = llm.bind(max_tokens=200).invoke(prompt)

    return {
        "trend_findings": [response.content]
    }

def application_analyst_node(state: ResearchState)-> dict:

    topic = state["topic"]

    
    prompt = f"""
You are a Senior Industry Research and Application Analyst.

Your task is to investigate the practical applications
of the following topic:

TOPIC: {topic}

RESEARCH OBJECTIVES:

1. INDUSTRY APPLICATIONS
   - Identify industries where this technology or topic is used.
   - Explain how it is applied in each industry.
   - Describe its role in different business environments.

2. REAL-WORLD USE CASES
   - Identify practical use cases.
   - Explain the problem being addressed.
   - Describe how the technology provides a solution.

3. BUSINESS APPLICATIONS
   - Explain how businesses can implement it.
   - Identify operational and strategic applications.
   - Describe its contribution to productivity and efficiency.

4. BENEFITS AND VALUE
   - Explain the benefits for organizations and individuals.
   - Analyze possible improvements in cost, performance,
     productivity, and decision-making.

5. IMPLEMENTATION REQUIREMENTS
   - Explain the resources required for implementation.
   - Identify relevant technologies and infrastructure.
   - Discuss skills and expertise needed.

6. LIMITATIONS AND CHALLENGES
   - Identify practical implementation difficulties.
   - Explain financial, technical, operational, and ethical issues.
   - Describe possible limitations in real-world environments.

7. FUTURE APPLICATIONS
   - Identify potential new use cases.
   - Explain how applications may expand in the future.
   - Highlight industries with potential for further adoption.

OUTPUT REQUIREMENTS:

- Use professional industry research language.
- Provide detailed explanations.
- Include practical examples wherever possible.
- Separate existing applications from hypothetical possibilities.
- Do not invent company case studies or performance statistics.
- Avoid repeating the findings of the other research agents.

Your goal is to produce comprehensive application research
that demonstrates the practical value of the topic.
"""
    
    response = llm.bind(max_tokens=200).invoke(prompt)

    return {
        "application_findings": [response.content]
    }

def research_compiler_node(state: ResearchState) -> dict:

    topic = state["topic"]

    research = str(state["research_findings"])[:1200]
    trends = str(state["trend_findings"])[:1200]
    applications = str(state["application_findings"])[:1200]

    prompt = f"""
You are a professional research compiler.

Research Topic: {topic}

FOUNDATIONAL RESEARCH:
{research}

INDUSTRY TRENDS:
{trends}

REAL-WORLD APPLICATIONS:
{applications}

TASK:
Combine all three research findings into one
well-organized document.

Requirements:
1. Remove repeated information.
2. Preserve important findings.
3. Use clear headings.
4. Connect research, trends, and applications.
5. Do not invent facts or statistics.
6. Keep the compiled document between 300-400 words.

Return only the compiled research document.
"""

    response = llm.bind(max_tokens=350).invoke(prompt)
    return {
        "compiled_research": response.content
    }
   


def final_report_node(state: ResearchState) -> dict:

    topic = state["topic"]
    compiled_research = state["compiled_research"]

    prompt = f"""
    You are a Professional Research Report Writer.

    Create a high-quality final research report based on
    the compiled research provided below.

    RESEARCH TOPIC:
    {topic}

    COMPILED RESEARCH:
    {compiled_research}

    REPORT STRUCTURE:

    1. Title
    2. Executive Summary
    3. Introduction
    4. Key Research Findings
    5. Current Industry Trends
    6. Real-World Applications
    7. Opportunities
    8. Challenges and Limitations
    9. Future Outlook
    10. Conclusion

    INSTRUCTIONS:

    - Use professional and clear language.
    - Organize the report with headings and subheadings.
    - Avoid unnecessary repetition.
    - Preserve important research insights.
    - Do not create fake statistics or references.
    - Make the report informative and easy to understand.

    Return the complete final research report.
    """

    response = llm.bind(max_tokens=700).invoke(prompt)

    return {
        "final_report": response.content
    }

# Create the graph
graph = StateGraph(ResearchState)

# Add parallel analyst nodes
graph.add_node("research_analyst", research_analyst_node)
graph.add_node("trend_analyst", trend_analyst_node)
graph.add_node("application_analyst", application_analyst_node)

# Add compiler and final report nodes
graph.add_node("research_compiler", research_compiler_node)
graph.add_node("final_report", final_report_node)

# START: Launch all three analyst nodes
graph.add_edge(START, "research_analyst")
graph.add_edge(START, "trend_analyst")
graph.add_edge(START, "application_analyst")

# Wait for all three analysts to finish
graph.add_edge(
    ["research_analyst", "trend_analyst", "application_analyst"],
    "research_compiler"
)

# Compiler → Final Report
graph.add_edge("research_compiler", "final_report")

# Final Report → END
graph.add_edge("final_report", END)

# Compile the workflow
app = graph.compile()







    