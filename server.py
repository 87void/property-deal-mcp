from mcp.server.mcpserver import MCPServer

mcp = MCPServer("property-deal")

PROPERTIES = {
    "p1": {"address": "12 Oak St", "price": 250000, "annual_rent": 24000, "annual_expenses": 8000},
    "p2": {"address": "88 Pine Ave", "price": 400000, "annual_rent": 36000, "annual_expenses": 14000},
}

@mcp.tool()
def list_properties() -> list[dict]:
    """List all properties with their IDs and addresses."""
    return [{"id": k, "address": v["address"]} for k, v in PROPERTIES.items()]

@mcp.tool()
def calculate_cap_rate(property_id: str) -> dict:
    """Calculate the cap rate (net operating income / price) for a property."""
    p = PROPERTIES.get(property_id)
    if p is None:
        raise ValueError(f"Unknown property_id: {property_id}")
    noi = p["annual_rent"] - p["annual_expenses"]
    return {"property_id": property_id, "noi": noi, "cap_rate_pct": round(noi / p["price"] * 100, 2)}

if __name__ == "__main__":
    mcp.run()
