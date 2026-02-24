## Importing libraries and files
import os
from dotenv import load_dotenv
load_dotenv()

import pdfplumber
from crewai.tools import tool

## Max characters sent to the LLM (keeps token usage within free-tier limits)
MAX_CHARS = 6000

## Defining the PDF reader as a proper crewai tool
@tool("Read Financial Document")
def read_data_tool(path: str = 'data/sample.pdf') -> str:
    """Read and extract text content from a PDF financial document.

    Args:
        path: Path of the pdf file. Defaults to 'data/sample.pdf'.

    Returns:
        Extracted text content of the financial document (truncated to fit model limits).
    """
    full_report = ""
    with pdfplumber.open(path) as pdf:
        for page in pdf.pages:
            content = page.extract_text() or ""

            # Remove extra whitespaces and format properly
            while "\n\n" in content:
                content = content.replace("\n\n", "\n")

            full_report += content + "\n"

            # Stop reading once we have enough content
            if len(full_report) >= MAX_CHARS:
                break

    return full_report[:MAX_CHARS]

## Namespace class for backward compatibility with agents.py / task.py imports
class FinancialDocumentTool():
    read_data_tool = read_data_tool

## Creating Investment Analysis Tool
class InvestmentTool:
    @staticmethod
    def analyze_investment_tool(financial_document_data):
        # Process and analyze the financial document data
        processed_data = financial_document_data

        # Clean up the data format - remove double spaces efficiently
        processed_data = " ".join(processed_data.split())

        # TODO: Implement investment analysis logic here
        return "Investment analysis functionality to be implemented"

## Creating Risk Assessment Tool
class RiskTool:
    @staticmethod
    def create_risk_assessment_tool(financial_document_data):
        # TODO: Implement risk assessment logic here
        return "Risk assessment functionality to be implemented"
