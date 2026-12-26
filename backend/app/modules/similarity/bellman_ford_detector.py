import math
from typing import Any, Dict, List, Optional, Tuple

class BellmanFordCollusionDetector:
    """
    Graph-Theoretic Collusion Ring Detection using the Bellman-Ford Algorithm with Negative Logarithm Weight Transformation.

    Mathematical Invariant:
    A multi-hop collusion ring (A -> B -> C -> A) where the product of similarities exceeds threshold T
    corresponds to a negative weight cycle in the transformed graph:
        w(u, v) = -ln(S(u, v)) + ln(T)
    """

    def __init__(self, threshold: float = 0.65):
        self.threshold = threshold

    def detect_collusion_cycles(
        self,
        nodes: List[Dict[str, Any]],
        pairwise_similarities: List[Dict[str, Any]]
    ) -> Dict[str, Any]:
        """
        Executes Bellman-Ford negative cycle analysis across submissions graph.
        
        Returns:
            - graph_nodes: List of submission vertices
            - graph_edges: List of directed weighted edges
            - detected_cycles: List of identified collusion rings with full cycle paths
            - total_cycles_found: int
        """
        node_ids = [n["id"] for n in nodes]
        node_map = {n["id"]: n for n in nodes}
        n_count = len(node_ids)

        if n_count < 2:
            return {
                "nodes": nodes,
                "edges": [],
                "cycles": [],
                "has_collusion": False,
                "total_cycles": 0
            }

        # Build Directed Edges
        # If similarity S(u, v) >= threshold, edge weight w(u, v) = -ln(S) + ln(threshold) < 0
        edges: List[Dict[str, Any]] = []
        for pair in pairwise_similarities:
            u = pair.get("submission_a_id")
            v = pair.get("submission_b_id")
            score = float(pair.get("score_pct", pair.get("total_similarity", 0.0)))
            if score > 1.0:
                score = score / 100.0  # Normalize 0.0 - 1.0

            if score > 0.05 and u in node_map and v in node_map:
                # Transformed weight
                safe_score = max(score, 1e-7)
                trans_weight = -math.log(safe_score) + math.log(self.threshold)

                # Directed edge u -> v
                edges.append({
                    "source": u,
                    "target": v,
                    "source_name": node_map[u].get("filename", u),
                    "target_name": node_map[v].get("filename", v),
                    "similarity_pct": round(score * 100, 1),
                    "weight": round(trans_weight, 4),
                    "is_negative": trans_weight < 0
                })

                # Directed edge v -> u
                edges.append({
                    "source": v,
                    "target": u,
                    "source_name": node_map[v].get("filename", v),
                    "target_name": node_map[u].get("filename", u),
                    "similarity_pct": round(score * 100, 1),
                    "weight": round(trans_weight, 4),
                    "is_negative": trans_weight < 0
                })

        # Run Bellman-Ford Negative Cycle Detection
        dist: Dict[str, float] = {nid: 0.0 for nid in node_ids}
        pred: Dict[str, Optional[str]] = {nid: None for nid in node_ids}

        # Relax all edges |V| - 1 times
        for _ in range(n_count - 1):
            for edge in edges:
                u, v, w = edge["source"], edge["target"], edge["weight"]
                if dist[u] + w < dist[v]:
                    dist[v] = dist[u] + w
                    pred[v] = u

        # Check for negative weight cycles on |V|-th pass
        cycle_nodes_set = set()
        detected_cycles: List[Dict[str, Any]] = []

        for edge in edges:
            u, v, w = edge["source"], edge["target"], edge["weight"]
            if dist[u] + w < dist[v]:
                # Negative cycle detected! Trace back to find cycle
                curr = v
                for _ in range(n_count):
                    if curr in pred and pred[curr] is not None:
                        curr = pred[curr]

                # Extract the cycle safely with loop bounds
                cycle = []
                p = curr
                visited_in_cycle = set()
                while True:
                    cycle.append(p)
                    if p in visited_in_cycle and len(cycle) > 1:
                        break
                    visited_in_cycle.add(p)
                    if len(cycle) > n_count + 2:
                        break
                    if p in pred and pred[p] is not None:
                        p = pred[p]
                    else:
                        break

                cycle.reverse()
                if len(cycle) >= 3:
                    cycle_tuple = tuple(sorted(cycle[:-1]))
                    if cycle_tuple not in cycle_nodes_set:
                        cycle_nodes_set.add(cycle_tuple)
                        
                        cycle_path_names = [node_map[cid].get("filename", cid) for cid in cycle if cid in node_map]
                        detected_cycles.append({
                            "cycle_id": f"RING_{len(detected_cycles) + 1:03d}",
                            "cycle_length": len(cycle) - 1,
                            "node_ids": cycle,
                            "node_names": cycle_path_names,
                            "cycle_cost": round(sum(edge["weight"] for edge in edges if edge["source"] in cycle and edge["target"] in cycle), 3),
                            "risk_tier": "CRITICAL COLLUSION RING",
                            "algorithm": "Bellman-Ford Negative Weight Cycle Relaxation O(V*E)"
                        })

        return {
            "nodes": nodes,
            "edges": edges,
            "cycles": detected_cycles,
            "has_collusion": len(detected_cycles) > 0,
            "total_cycles": len(detected_cycles)
        }
