import json

ORDERS = {
    "ORD-101": "Shipped - Arriving tomorrow",
    "ORD-102": "Processing at warehouse",
}

def execute_order_tool(llm_args_json: str) -> str:
    try:
        data = json.loads(llm_args_json)
        order_id = data["order_id"]

        if(order_id[:4] != "ORD-"):
            raise ValueError("Invalid prefix")
        
        if(order_id == "ORD-999"):
            raise TimeoutError("DB timeout")
        
        return ORDERS.get(order_id, "Order not found.")
    except json.JSONDecodeError: 
        return "Tool Error: Malformed JSON arguments."
    except (KeyError, ValueError): 
        return "Tool Error: Provide a valid order_id starting with 'ORD-'."
    except TimeoutError: 
        return "Tool Error: Order database timed out. Retry later."


# Test cases simulating different LLM and network failures
print("1. Valid:      ", execute_order_tool('{"order_id": "ORD-101"}'))
print("2. Bad JSON:   ", execute_order_tool('{"order_id": "ORD-101"'))       # Missing closing }
print("3. Bad Schema: ", execute_order_tool('{"id": "101"}'))                # Wrong key / format
print("4. DB Timeout: ", execute_order_tool('{"order_id": "ORD-999"}'))       # Simulated timeout

