from tools import (
    search_products,
    get_product,
    get_order,
    evaluate_return
)


class RetailAIAgent:

    def invoke(self, query):
        query_lower = query.lower()

        if "order" in query_lower or "return" in query_lower:
            return {"output": self.handle_support(query)}

        return {"output": self.handle_shopping(query)}

    def handle_shopping(self, query):
        query_lower = query.lower()
        filters = {}

        if "under $" in query_lower:
            try:
                price = int(query_lower.split("under $")[1].split()[0])
                filters["max_price"] = price
            except:
                pass

        if "size" in query_lower:
            try:
                size = query_lower.split("size")[1].split()[0]
                filters["size"] = size
            except:
                pass

        tags = []
        for tag in ["modest", "evening", "lace", "cocktail", "sleeve", "flowy"]:
            if tag in query_lower:
                tags.append(tag)

        filters["tags"] = tags

        if "sale" in query_lower:
            filters["sale_only"] = True

        results = search_products(filters)

        return {"output": f"Recommended products: {results}"}

    def handle_support(self, query):
        words = query.split()
        order_id = None

        for word in words:
            if word.isdigit():
                order_id = int(word)
                break

        if not order_id:
            return {"output": "Please provide a valid order ID."}

        result = evaluate_return(order_id)

        return {"output": f"Return status: {result}"}


agent = RetailAIAgent()