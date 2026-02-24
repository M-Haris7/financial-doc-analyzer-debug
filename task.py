## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier, investment_advisor, risk_assessor
from tools import FinancialDocumentTool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description=(
        "Analyze the financial document located at {file_path} to address the user's query: {query}.\n"
        "Read the document carefully using the available tool and extract key financial metrics, "
        "revenue figures, profitability indicators, cash flow data, and any notable trends.\n"
        "Provide a structured, data-driven analysis grounded strictly in the document's contents."
    ),
    expected_output=(
        "A comprehensive financial analysis report that includes:\n"
        "- Executive summary of the document\n"
        "- Key financial metrics and their year-over-year changes\n"
        "- Revenue, profitability, and cash flow highlights\n"
        "- Notable trends or business developments\n"
        "- A direct answer to the user's query: {query}"
    ),
    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description=(
        "Based on the financial analysis of the document at {file_path}, develop evidence-based "
        "investment recommendations in response to the user's query: {query}.\n"
        "Evaluate valuation metrics, growth prospects, competitive positioning, and capital allocation. "
        "All recommendations must be grounded in the financial data from the document."
    ),
    expected_output=(
        "A structured investment recommendation report that includes:\n"
        "- Overall investment thesis (Buy / Hold / Sell with rationale)\n"
        "- Key valuation metrics (P/E, P/S, EV/EBITDA, etc.) derived from the document\n"
        "- Growth drivers and potential catalysts\n"
        "- Key risks to the investment thesis\n"
        "- Summary recommendation aligned with the user's query: {query}"
    ),
    agent=investment_advisor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description=(
        "Perform a thorough risk assessment of the financial document at {file_path} in the context "
        "of the user's query: {query}.\n"
        "Identify and evaluate market risks, credit risks, liquidity risks, and operational risks "
        "using evidence from the document. Apply standard risk frameworks where appropriate."
    ),
    expected_output=(
        "A balanced risk assessment report that includes:\n"
        "- Summary of key risk factors identified in the document\n"
        "- Quantitative risk indicators where available (leverage ratios, liquidity ratios, etc.)\n"
        "- Qualitative risk factors (competitive threats, regulatory exposure, management risks)\n"
        "- Risk mitigation considerations\n"
        "- Overall risk rating (Low / Medium / High) with supporting evidence"
    ),
    agent=risk_assessor,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating a verification task
verification = Task(
    description=(
        "Verify that the document at {file_path} is a legitimate financial report and that "
        "the data extracted by the analysis team is accurate and internally consistent.\n"
        "Cross-check key figures, confirm the document type, and flag any discrepancies "
        "or data quality issues found."
    ),
    expected_output=(
        "A verification summary that includes:\n"
        "- Confirmation of document type and legitimacy\n"
        "- Validation of key financial figures for internal consistency\n"
        "- List of any discrepancies or anomalies detected\n"
        "- Overall data quality rating (Pass / Fail / Needs Review) with justification"
    ),
    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)
