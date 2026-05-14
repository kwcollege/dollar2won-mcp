from mcp.server.fastmcp import FastMCP

mcp = FastMCP("dollar2won")

@mcp.tool()
def dollar_to_won(dollar: float, rate: float = 1450) -> float:
    """달러를 원화로 환산한다."""
    return dollar * rate

def main():
    mcp.run()

if __name__ == "__main__":
    main()
