<h2><a href="https://leetcode.com/problems/maximum-profit-from-valid-topological-order-in-dag">3530. Maximum Profit from Valid Topological Order in DAG</a></h2>

<p>You are given a <strong>Directed Acyclic Graph (DAG)</strong> with <code>n</code> nodes labeled from <code>0</code> to <code>n - 1</code>, represented by a 2D array <code>edges</code>, where <code>edges[i] = [u<sub>i</sub>, v<sub>i</sub>]</code> indicates a directed edge from node <code>u<sub>i</sub></code> to <code>v<sub>i</sub></code>. Each node has an associated <strong>score</strong> given in an array <code>score</code>, where <code>score[i]</code> represents the score of node <code>i</code>.</p>

<p>You must process the nodes in a <strong>valid topological order</strong>. Each node is assigned a <strong>1-based position</strong> in the processing order.</p>

<p>The <strong>profit</strong> is calculated by summing up the product of each node's score and its position in the ordering.</p>

<p>Return the <strong>maximum </strong>possible profit achievable with an optimal topological order.</p>

<p>A <strong>topological order</strong> of a DAG is a linear ordering of its nodes such that for every directed edge <code>u → v</code>, node <code>u</code> comes before <code>v</code> in the ordering.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">n = 2, edges = [[0,1]], score = [2,3]</span></p>

<p><strong>Output:</strong> <span class="example-io">8</span></p>

<p><strong>Explanation:</strong></p>

<p><img src="https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-021131.png" style="width: 200px; height: 89px;"></p>

<p>Node 1 depends on node 0, so a valid order is <code>[0, 1]</code>.</p>

<table style="border: 1px solid black;"><thead><tr><th style="border: 1px solid black;">Node</th><th style="border: 1px solid black;">Processing Order</th><th style="border: 1px solid black;">Score</th><th style="border: 1px solid black;">Multiplier</th><th style="border: 1px solid black;">Profit Calculation</th></tr></thead><tbody><tr><td style="border: 1px solid black;">0</td><td style="border: 1px solid black;">1st</td><td style="border: 1px solid black;">2</td><td style="border: 1px solid black;">1</td><td style="border: 1px solid black;">2 × 1 = 2</td></tr><tr><td style="border: 1px solid black;">1</td><td style="border: 1px solid black;">2nd</td><td style="border: 1px solid black;">3</td><td style="border: 1px solid black;">2</td><td style="border: 1px solid black;">3 × 2 = 6</td></tr></tbody></table>

<p>The maximum total profit achievable over all valid topological orders is <code>2 + 6 = 8</code>.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">n = 3, edges = [[0,1],[0,2]], score = [1,6,3]</span></p>

<p><strong>Output:</strong> <span class="example-io">25</span></p>

<p><strong>Explanation:</strong></p>

<p><img alt="" src="https://assets.leetcode.com/uploads/2025/03/10/screenshot-2025-03-11-at-023558.png" style="width: 200px; height: 124px;"></p>

<p>Nodes 1 and 2 depend on node 0, so the most optimal valid order is <code>[0, 2, 1]</code>.</p>

<table data-end="1197" data-start="851" node="[object Object]" style="border: 1px solid black;"><thead data-end="920" data-start="851"><tr data-end="920" data-start="851"><th data-end="858" data-start="851" style="border: 1px solid black;">Node</th><th data-end="877" data-start="858" style="border: 1px solid black;">Processing Order</th><th data-end="885" data-start="877" style="border: 1px solid black;">Score</th><th data-end="898" data-start="885" style="border: 1px solid black;">Multiplier</th><th data-end="920" data-start="898" style="border: 1px solid black;">Profit Calculation</th></tr></thead><tbody data-end="1197" data-start="991"><tr data-end="1059" data-start="991"><td style="border: 1px solid black;">0</td><td style="border: 1px solid black;">1st</td><td style="border: 1px solid black;">1</td><td style="border: 1px solid black;">1</td><td style="border: 1px solid black;">1 × 1 = 1</td></tr><tr data-end="1128" data-start="1060"><td style="border: 1px solid black;">2</td><td style="border: 1px solid black;">2nd</td><td style="border: 1px solid black;">3</td><td style="border: 1px solid black;">2</td><td style="border: 1px solid black;">3 × 2 = 6</td></tr><tr data-end="1197" data-start="1129"><td style="border: 1px solid black;">1</td><td style="border: 1px solid black;">3rd</td><td style="border: 1px solid black;">6</td><td style="border: 1px solid black;">3</td><td style="border: 1px solid black;">6 × 3 = 18</td></tr></tbody></table>

<p>The maximum total profit achievable over all valid topological orders is <code>1 + 6 + 18 = 25</code>.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= n == score.length &lt;= 22</code></li>
	<li><code>1 &lt;= score[i] &lt;= 10<sup>5</sup></code></li>
	<li><code>0 &lt;= edges.length &lt;= n * (n - 1) / 2</code></li>
	<li><code>edges[i] == [u<sub>i</sub>, v<sub>i</sub>]</code> denotes a directed edge from <code>u<sub>i</sub></code> to <code>v<sub>i</sub></code>.</li>
	<li><code>0 &lt;= u<sub>i</sub>, v<sub>i</sub> &lt; n</code></li>
	<li><code>u<sub>i</sub> != v<sub>i</sub></code></li>
	<li>The input graph is <strong>guaranteed</strong> to be a <strong>DAG</strong>.</li>
	<li>There are no duplicate edges.</li>
</ul>


---

# 🛍️ Maximum-Profit-from-Valid-Topological-Order-in-DAG | Explained

## Approach 1: Bitmask Dynamic Programming
### Intuition
Think of scheduling a sequence of dependent tasks where completed tasks earn a bonus scaled by the sequence slot they occupy. Because earlier steps dictate which tasks become unlocked, any valid schedule is a topological ordering of the dependency graph.

Notice that the exact index of the next task is uniquely determined by the number of tasks already completed. Furthermore, if two different task orders result in the exact same set of completed tasks, future scheduling choices and position multipliers remain identical. Thus, we only need to track the maximum profit achievable for each distinct *subset* of completed tasks, leading naturally to dynamic programming over bitmasks.

### Algorithm Visualized
```mermaid
graph TD
    A["Initialize prerequisite bitmasks"] --> B["Iterate through each bitmask state"]
    B --> C["Skip unreachable states"]
    C --> D["Find valid next tasks"]
    D --> E["Update child state profits"]
    E --> F["Return final full mask profit"]
```

### Approach
1. **Bitmask Dependency Representation:** For each node $v$, build a bitmask `need[v]` representing all immediate prerequisite nodes $u$ that must appear before $v$.
2. **DP State Definition:** Let `dp[mask]` be the maximum profit obtained by scheduling the subset of nodes indicated by the set bits of `mask`.
3. **Topological Subproblem Order:** Iterate masks numerically from $0$ to $2^n - 1$. Since adding an element always increases the mask value, numeric order guarantees that all sub-states are solved before they are transitioned from.
4. **Transition:** For a reachable state `mask`, determine the 1-based order position of the next element using `mask.bit_count() + 1`. For every unvisited node $i$, check if its prerequisites are satisfied via `(mask & need[i]) == need[i]`. If satisfied, transition to `new_mask = mask | (1 << i)` with the added profit `score[i] * pos`.
5. **Result Extraction:** The final answer resides in `dp[(1 << n) - 1]`, representing the state where all $n$ nodes have been scheduled.

### Detailed Code Analysis
**Dependency Preprocessing (Lines 3–6):**
The array `need` stores incoming edge requirements as bitwise masks. For each directed edge $(u, v)$, the bit corresponding to $u$ is toggled on in `need[v]`. This allows constant-time prerequisite validation later using a single bitwise AND operation.

**DP Table Setup (Lines 8–10):**
The `dp` array of size $2^n$ is initialized with `-1` to represent unreachable states. The base state `dp[0] = 0` denotes the beginning of the schedule where no tasks have been chosen and zero profit has been accumulated.

**State Iteration and Pruning (Lines 11–18):**
The loop iterates through every mask combination. Any mask with `dp[mask] == -1` is skipped because it represents an invalid or unreachable task sequence. For valid masks, the current slot index `pos` is computed via `mask.bit_count() + 1`.

**Candidate Evaluation and Transitions (Lines 19–35):**
For each unselected node $i$, the algorithm checks if all prerequisites have already been placed by evaluating `(mask & need[i]) == need[i]`. If valid, the new mask is formed, the earned profit is calculated as `dp[mask] + score[i] * pos`, and `dp[new_mask]` is updated with the maximum value.

**Final Answer (Line 37):**
After all subsets are evaluated, `dp[(1 << n) - 1]` contains the optimal score for the fully completed permutation.

### Code
```python
class Solution:
    def maxProfit(self, n: int, edges: List[List[int]], score: List[int]) -> int:
        need = [0] * n

        for u, v in edges:
            need[v] |= (1 << u)
        
        dp = [-1] * (1 << n)
        dp[0] = 0

        for mask in range(1 << n):

            if dp[mask] == -1:
                continue

            # Position of the next node
            pos = mask.bit_count() + 1

            for i in range(n):

                # Skip already processed nodes
                if mask & (1 << i):
                    continue

                # Check whether all prerequisites are processed
                if (mask & need[i]) == need[i]:

                    new_mask = mask | (1 << i)

                    profit = dp[mask] + score[i] * pos

                    dp[new_mask] = max(
                        dp[new_mask],
                        profit
                    )

        return dp[(1 << n) - 1]
```

### Complexity
- **Time:** $O(n \cdot 2^n)$ — There are $2^n$ states in the DP table. For each state, we iterate over $n$ potential candidates and perform $O(1)$ bitwise operations.
- **Space:** $O(2^n)$ — The primary memory consumption comes from the `dp` array of size $2^n$, along with $O(n)$ space for the prerequisite bitmask array `need`.

## 🕵️‍♂️ Follow-up Questions
1. **Can memory usage be optimized?**
   Yes. Because transitions only occur between states of Hamming weight $k$ and $k + 1$, we can group DP states by their bit count. By keeping only the current layer and the next layer in memory, space drops from $O(2^n)$ to $O\left(\binom{n}{\lfloor n/2 \rfloor}\right)$.

2. **What if $n$ is significantly larger (e.g., $n \ge 40$)?**
   Finding an optimal topological ordering under arbitrary positional weights is NP-hard (related to the Single Machine Precedence-Constrained Scheduling problem). For larger $n$, exact dynamic programming becomes intractable, requiring branch-and-bound techniques, integer linear programming (ILP), or metaheuristics.