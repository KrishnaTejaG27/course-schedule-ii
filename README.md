# Course Schedule II

Python solution for the Blind 75 **Course Schedule II** problem using **BFS-based Topological Sort**.

---

## Problem

There are `numCourses` courses labeled from `0` to `numCourses - 1`.

You are given prerequisite pairs:

```text
[course, prerequisite]
```

This means the prerequisite course must be completed before the specified course.

Return a valid ordering of all courses.

If it is impossible to finish all courses because of a cycle, return an empty list.

---

## Example 1

Input:

```text
numCourses = 2
prerequisites = [[1,0]]
```

Graph:

```text
0 → 1
```

Output:

```text
[0,1]
```

---

## Example 2

Input:

```text
numCourses = 4

prerequisites = [
    [1,0],
    [2,0],
    [3,1],
    [3,2]
]
```

Possible output:

```text
[0,1,2,3]
```

Another valid output is:

```text
[0,2,1,3]
```

Multiple valid topological orderings may exist.

---

## Example 3

Input:

```text
numCourses = 2

prerequisites = [
    [1,0],
    [0,1]
]
```

A cycle exists:

```text
0 → 1 → 0
```

Output:

```text
[]
```

---

## Approach

Use **Kahn's Algorithm**, a BFS-based topological sorting algorithm.

### Step 1: Build the graph

For every prerequisite:

```text
[course, prerequisite]
```

create an edge:

```text
prerequisite → course
```

### Step 2: Calculate in-degree

`indegree[i]` represents the number of prerequisites currently required by course `i`.

Courses with:

```text
indegree == 0
```

can be taken immediately.

### Step 3: Process courses using BFS

Add all courses with zero in-degree to a queue.

For each course removed from the queue:

1. Add it to the result ordering.
2. Remove its outgoing edges.
3. Decrease the in-degree of dependent courses.
4. Add newly available courses to the queue.

### Step 4: Detect a cycle

If every course appears in the result:

```text
len(order) == numCourses
```

return the ordering.

Otherwise, a cycle exists and we return:

```text
[]
```

---

## Complexity Analysis

### Time Complexity

```text
O(V + E)
```

Where:

- `V` = number of courses
- `E` = number of prerequisite relationships

### Space Complexity

```text
O(V + E)
```

The graph, in-degree array, queue, and result require additional memory.

---

## Key Concepts

- Directed Graph
- Breadth-First Search
- Topological Sort
- Kahn's Algorithm
- In-degree
- Cycle Detection

---

## Course Schedule vs Course Schedule II

### Course Schedule

Answers:

```text
Can all courses be completed?
```

Returns:

```text
True / False
```

### Course Schedule II

Answers:

```text
What is a valid order for completing the courses?
```

Returns:

```text
A list containing the course ordering
```

Both problems use the same underlying topological-sort pattern.

---

## Files

```text
solution.py
test_solution.py
README.md
```

---

## Run

```
python3 solution.py
```

Run tests:

```
python3 test_solution.py
```

---

## Status

✅ Completed
