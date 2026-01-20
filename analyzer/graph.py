from collections import defaultdict, deque

class DependencyGraph:
    def __init__(self, graph):
        self.graph = graph
        self.reverse = defaultdict(list)

        for svc, deps in graph.items():
            for dep in deps:
                self.reverse[dep].append(svc)

    def blast_radius(self, failed_service):
        affected = set()
        queue = deque([failed_service])

        while queue:
            current = queue.popleft()
            for dependent in self.reverse[current]:
                if dependent not in affected:
                    affected.add(dependent)
                    queue.append(dependent)

        return affected
