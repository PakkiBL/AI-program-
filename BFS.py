from collections import deque

def bfs(graph, start):
    """
    Perform Breadth-First Search on a graph
    
    Args:
        graph (dict): Adjacency list representation of the graph
        start (str/int): Starting node for BFS
        
    Returns:
        list: The order in which nodes were visited
    """
    # Create a queue for BFS
    queue = deque()
    
    # Mark the start node as visited and enqueue it
    visited = set()
    visited.add(start)
    queue.append(start)
    
    # List to store the traversal order
    traversal_order = []
    
    while queue:
        # Dequeue a vertex from queue
        current_node = queue.popleft()
        traversal_order.append(current_node)
        
        # Get all adjacent vertices of the dequeued vertex.
        # If an adjacent hasn't been visited, mark it visited and enqueue it
        for neighbor in graph[current_node]:
            if neighbor not in visited:
                visited.add(neighbor)
                queue.append(neighbor)
    
    return traversal_order


# Example usage
if __name__ == "__main__":
    # Sample graph represented as adjacency list
    graph = {
        'A': ['B', 'C'],
        'B': ['A', 'D', 'E'],
        'C': ['A', 'F'],
        'D': ['B'],
        'E': ['B', 'F'],
        'F': ['C', 'E']
    }
    
    print("BFS Traversal:")
    print(bfs(graph, 'A'))  # Starting from node 'A'