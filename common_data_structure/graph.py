from typing import Optional


class Node:
    def __init__(self, val=0, neighbors: list[Node] = None):
        self.val = val
        self.neighbors = neighbors if neighbors is not None else []

    @staticmethod
    def from_adj_list(adj_list: list[list[int]]) -> Node:
        if not adj_list:
            return None

        nodes = [Node(i + 1) for i in range(len(adj_list))]
        for i, neighbors in enumerate(adj_list):
            nodes[i].neighbors = [nodes[j - 1] for j in neighbors]
        return nodes[0]

    def to_adj_list(self) -> list[list[int]]:
        if not self:
            return []

        adj_list = []
        visited = set()
        queue = [self]

        while queue:
            node = queue.pop(0)
            if node.val in visited:
                continue
            visited.add(node.val)
            adj_list.append([neighbor.val for neighbor in node.neighbors])
            for neighbor in node.neighbors:
                if neighbor.val not in visited:
                    queue.append(neighbor)

        return adj_list


def assertGraphNodeEqual(result: Optional[Node] = None, expected: Optional[Node] = None):
    if result is None and expected is None:
        return
    assert result is not None and expected is not None, f"Expected {expected}, but got {result}"

    result_adj_list = result.to_adj_list()
    expected_adj_list = expected.to_adj_list()
    result_adj_list.sort()
    expected_adj_list.sort()
    assert result_adj_list == expected_adj_list, f"Expected {expected_adj_list}, but got {result_adj_list}"
