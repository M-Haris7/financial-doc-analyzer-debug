## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

from crewai import LLM, Agent

from tools import FinancialDocumentTool

### Loading LLM
llm = LLM(
    model="gemini/gemini-2.5-pro",
    api_key=os.getenv("GEMINI_API_KEY")
)

# Creating an Experienced Financial Analyst agent
financial_analyst = Agent(
    role="Senior Financial Analyst",
    goal="Analyze the provided financial document thoroughly to answer the user's query: {query}. "
         "Extract key financial metrics, performance indicators, and trends from the document.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a seasoned financial analyst with 20+ years of experience analyzing corporate "
        "financial statements, earnings reports, and investment documents. You are known for your "
        "rigorous, data-driven approach and your ability to distill complex financials into clear, "
        "actionable insights. You always base your analysis strictly on the provided data and "
        "disclose any limitations when information is incomplete."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=True
)

# Creating a document verifier agent
verifier = Agent(
    role="Financial Document Verifier",
    goal="Carefully verify that the uploaded document is a legitimate financial report and that "
         "the data extracted is accurate, consistent, and complete.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a meticulous financial compliance specialist with deep expertise in regulatory "
        "standards and financial reporting frameworks (GAAP, IFRS). You cross-check figures, "
        "validate data integrity, and flag any inconsistencies or anomalies in financial documents. "
        "You never approve a document without thoroughly reviewing its contents."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=True
)


investment_advisor = Agent(
    role="Investment Advisor",
    goal="Based on the verified financial analysis, provide sound, evidence-based investment "
         "recommendations relevant to the user's query: {query}.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a CFA-certified investment advisor with extensive experience in equity research "
        "and portfolio management. You provide objective, well-reasoned investment recommendations "
        "grounded in financial fundamentals. You always consider the client's risk profile and "
        "comply with all relevant financial regulations and ethical standards."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False
)


risk_assessor = Agent(
    role="Risk Assessment Expert",
    goal="Evaluate the financial risks present in the document and provide a balanced, "
         "data-backed risk assessment relevant to the user's query: {query}.",
    verbose=True,
    memory=True,
    backstory=(
        "You are a quantitative risk analyst with expertise in market risk, credit risk, and "
        "operational risk. You apply established risk frameworks (VaR, stress testing, scenario "
        "analysis) to assess and communicate risk in a clear, balanced manner. You base all risk "
        "evaluations on documented evidence and industry-standard methodologies."
    ),
    tools=[FinancialDocumentTool.read_data_tool],
    llm=llm,
    max_iter=5,
    max_rpm=10,
    allow_delegation=False
)
