from collections import defaultdict, deque


class Solution:
    def sortItems(
        self, n: int, m: int, group: list[int], beforeItems: list[list[int]]
    ) -> list[int]:
        # Step 1: Give each ungrouped item (-1) its own unique group ID
        next_group_id = m
        for i in range(n):
            if group[i] == -1:
                group[i] = next_group_id
                next_group_id += 1

        total_groups = next_group_id

        # Step 2: Build item graph and group graph
        item_adj: list[list[int]] = [[] for _ in range(n)]
        item_indegree = [0] * n

        group_adj: list[set[int]] = [set() for _ in range(total_groups)]
        group_indegree = [0] * total_groups

        for curr in range(n):
            curr_group = group[curr]
            for prev in beforeItems[curr]:
                # Item dependency: prev -> curr
                item_adj[prev].append(curr)
                item_indegree[curr] += 1

                # Group dependency: group[prev] -> group[curr]
                prev_group = group[prev]
                if prev_group != curr_group and curr_group not in group_adj[prev_group]:
                    group_adj[prev_group].add(curr_group)
                    group_indegree[curr_group] += 1

        def topo_sort(adj, indegree: list[int], num_nodes: int) -> list[int]:
            q = deque([u for u in range(num_nodes) if indegree[u] == 0])
            order: list[int] = []

            while q:
                u = q.popleft()
                order.append(u)
                for v in adj[u]:
                    indegree[v] -= 1
                    if indegree[v] == 0:
                        q.append(v)

            return order if len(order) == num_nodes else []

        # Step 3: Topological sort on groups and items
        ordered_groups = topo_sort(group_adj, group_indegree, total_groups)
        if not ordered_groups:
            return []

        ordered_items = topo_sort(item_adj, item_indegree, n)
        if not ordered_items:
            return []

        # Step 4: Bucket sorted items by group, then emit in group order
        items_by_group: dict[int, list[int]] = defaultdict(list)
        for item in ordered_items:
            items_by_group[group[item]].append(item)

        result: list[int] = []
        for g in ordered_groups:
            result.extend(items_by_group[g])

        return result
