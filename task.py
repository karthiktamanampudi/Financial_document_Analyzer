## Importing libraries and files
from crewai import Task

from agents import financial_analyst, verifier
from tools import search_tool, FinancialDocumentTool

## Creating a task to help solve user's query
analyze_financial_document = Task(
    description="Analyze the financial document provided at {file_path} to thoroughly address the user's query: {query}.\n\
Read and extract key financial data including revenue, profit margins, earnings per share, debt ratios, \n\
and any other relevant metrics. Provide a comprehensive, data-driven analysis grounded in the document's content.\n\
Identify key trends, strengths, and areas of concern based solely on the actual financial data presented.",

    expected_output="""A structured financial analysis report including:
- Executive summary of the financial document
- Key financial metrics and their year-over-year changes
- Analysis of revenue, profitability, and cash flow
- Assessment of financial health and stability
- Direct answer to the user's query with supporting data from the document
- Data sources referenced from the actual document""",

    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating an investment analysis task
investment_analysis = Task(
    description="Based on the financial document at {file_path}, provide investment analysis addressing the user's query: {query}.\n\
Evaluate key investment indicators such as P/E ratio, EPS growth, return on equity, and debt-to-equity ratio.\n\
Assess whether the company's financial position supports a buy, hold, or sell recommendation.\n\
Base all recommendations strictly on the financial data in the document and established valuation methodologies.",

    expected_output="""A professional investment analysis including:
- Valuation summary based on key financial ratios
- Comparison with industry benchmarks where relevant
- Specific investment recommendation (buy/hold/sell) with clear rationale from the document
- Identified risks and opportunities grounded in the financial data
- Suggested portfolio allocation considerations based on the company's risk profile""",

    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

## Creating a risk assessment task
risk_assessment = Task(
    description="Conduct a thorough risk assessment of the financial document at {file_path} in relation to the user's query: {query}.\n\
Identify specific financial risks such as liquidity risk, credit risk, market risk, and operational risk.\n\
Use established risk frameworks and base all findings on the actual data in the financial document.\n\
Provide concrete, actionable risk mitigation strategies appropriate to the company's financial position.",

    expected_output="""A comprehensive risk assessment report including:
- Summary of key financial risks identified in the document
- Quantified risk metrics where data is available (e.g. debt ratios, liquidity ratios)
- Risk severity ratings with justification from the document data
- Recommended risk mitigation strategies tailored to the company's situation
- Assessment of overall financial stability and resilience""",

    agent=financial_analyst,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False,
)

    
verification = Task(
    description="Verify that the uploaded file at {file_path} is a valid financial document.\n\
Check that the document contains recognizable financial data such as financial statements, \n\
balance sheets, income statements, or cash flow statements.\n\
Confirm the document's structure, completeness, and readability before passing it to other agents.",

    expected_output="A verification report confirming:\n\
- Whether the document is a valid financial report (yes/no with explanation)\n\
- Type of financial document identified (e.g. annual report, quarterly earnings, balance sheet)\n\
- Summary of key sections found in the document\n\
- Any data quality issues or missing sections that analysts should be aware of",

    agent=verifier,
    tools=[FinancialDocumentTool.read_data_tool],
    async_execution=False
)