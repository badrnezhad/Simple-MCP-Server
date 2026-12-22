
import json
from pathlib import Path
from mcp.server import MCPServer

mcp = MCPServer("Holosen Orders")

ORDERS_FILE = Path(__file__).with_name("orders.json")


@mcp.tool()
def get_order(order_id: str) -> dict:
    """Get order details and remaining payment by order ID."""

    orders = json.loads(
        ORDERS_FILE.read_text(encoding="utf-8")
    )

    order = orders.get(order_id)

    if order is None:
        return {
            "order_id": order_id,
            "status": "not_found"
        }

    return {
        "order_id": order_id,
        **order,
        "remaining": order["total"] - order["paid"],
        "currency": "Toman"
    }


if __name__ == "__main__":
    mcp.run()
