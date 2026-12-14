class Solution:
    def braceExpansionII(self, expression: str) -> list[str]:
        # Each frame stores completed union terms and the current product.
        stack: list[tuple[set[str], set[str]]] = []
        union: set[str] = set()
        product = {""}

        for char in expression:
            if char == "{":
                stack.append((union, product))
                union, product = set(), {""}
            elif char == ",":
                union.update(product)
                product = {""}
            elif char == "}":
                union.update(product)
                group = union
                union, product = stack.pop()
                product = {prefix + suffix for prefix in product for suffix in group}
            else:
                product = {prefix + char for prefix in product}

        union.update(product)
        return sorted(union)
