"""Expose the same tools as an MCP server (Session 5), so Claude Code, or any MCP client,
can call them too.

    python -m app.mcp_server                       # runs over stdio
    claude mcp add finance-tools -- python -m app.mcp_server
"""
from fastmcp import FastMCP

from app import tools

mcp = FastMCP("finance-tools")


@mcp.tool
def gst_turnover(gstin: str, periods: list[str]) -> dict:
    """Declared taxable turnover (GSTR-3B) per return period (MMYYYY), in rupees."""
    return tools.gst_turnover(gstin, periods)


@mcp.tool
def bank_credit_summary(customer_ref: str) -> dict:
    """Monthly bank credits and the largest payer's share, after Account Aggregator consent."""
    return tools.bank_credit_summary(customer_ref)


@mcp.tool
def verify_gstin(gstin: str) -> dict:
    """Registration details for a GSTIN: name, constitution, registration date, status."""
    return tools.verify_gstin(gstin)


if __name__ == "__main__":
    mcp.run()
