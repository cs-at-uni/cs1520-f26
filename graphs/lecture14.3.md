# December 4, 2026
## Announcements:
* I fell and dropped my coffee this morning
* Our last quiz is next Monday December 7
* Let me know if you want to see my foot wound video
* Monday we'll take the quiz
* Tuesday we'll walk through cuckoo hashing again
  * we'll also answer questions on other labs
* Wednesday and Friday we'll make up quiz questions, answer questions
  regarding homework and labs, etc.

## Review Topic 0: Basic Graph Definitions
* define things like graph, node, edge, weight, independent set, coloring,
  degree, clique, path, directed acyclic graph (DAG)
  * might also ask if a graph is a clique or DAG or a valid k-coloring, etc.

## Review Topic 1: Graph Search
* I might give you a partial graph search implementation and ask you to
  complete it (DFS or BFS only)
  * Remember the 'frontier' is a __stack__ in DFS and a __queue__ in BFS
  * more specifically, you'll have to write the 'remove' and 'add' methods
    for each version (DFS and BFS)
  * so the Python version will have something like:
    * current_node = remove(frontier)
* Determine which search would be appropriate (DFS or BFS) given a problem
  description

## Review Topic 2: Representing Problems as Graph Problems
* Given a problem description in English, state how a graph could be used to
  solve it. Give what the nodes and edges would be, and then what problem
  you'd solve (DFS, BFS, shortest path, connectivity, graph coloring,
               maximum independent set)
  * no need to write code to solve the problem, just identify the problem

## Review Topic 3: Dijkstra's Algorithm
* Trace the order nodes would be "visited" in Dijkstra's shortest path
  algorithm.
  * Start at a particular node ("source")
  * Visit the "cheapest" node that is reachable from a visited node and
    record that node's cost
  * this will either be to trace the entire order or just the next visited
    node in the middle of an execution

## Review Topic 4: Randomized Algorithms
* discuss the value of randomization in solving certain problems:
  * it can provide an answer that is probably correct very quickly
    * "probably correct"
  * it can provide an answer that is correct usually very quickly
    * "probably fast"