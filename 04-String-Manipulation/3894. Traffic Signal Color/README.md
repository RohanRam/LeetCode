<h2><a href="https://leetcode.com/problems/traffic-signal-color">3894. Traffic Signal Color</a></h2>

<p>You are given an integer <code>timer</code> representing the remaining time (in seconds) on a traffic signal.</p>

<p>The signal follows these rules:</p>

<ul>
	<li>If <code>timer == 0</code>, the signal is <code>"Green"</code></li>
	<li>If <code>timer == 30</code>, the signal is <code>"Orange"</code></li>
	<li>If <code>30 &lt; timer &lt;= 90</code>, the signal is <code>"Red"</code></li>
</ul>

<p>Return the current state of the signal. If none of the above conditions are met, return <code>"Invalid"</code>.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">timer = 60</span></p>

<p><strong>Output:</strong> <span class="example-io">"Red"</span></p>

<p><strong>Explanation:</strong></p>

<p>Since <code>timer = 60</code>, and <code>30 &lt; timer &lt;= 90</code>, the answer is <code>"Red"</code>.</p>
</div>

<p><strong class="example">Example 2:</strong></p>

<div class="example-block">
<p><strong>Input:</strong> <span class="example-io">timer = 5</span></p>

<p><strong>Output:</strong> <span class="example-io">"Invalid"</span></p>

<p><strong>Explanation:</strong></p>

<p>Since <code>timer = 5</code>, it does not satisfy any of the given conditions, the answer is <code>"Invalid"</code>.</p>
</div>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= timer &lt;= 1000</code></li>
</ul>


---

# 🛍️ Traffic-Signal-Color | Explained

## Approach 1: Conditional Range Evaluation
### Intuition
Think of a physical traffic controller governed by a step timer. When the timer hits exact markers or falls within a designated active window, the controller triggers a corresponding colored lamp. Any reading falling outside the prescribed active intervals is flagged as an invalid state.

### Algorithm Visualized
```mermaid
flowchart TD
    A["Receive timer value"] --> B{"Is timer zero"}
    B -- "Yes" --> C["Emit Green signal"]
    B -- "No" --> D{"Is timer thirty"}
    D -- "Yes" --> E["Emit Orange signal"]
    D -- "No" --> F{"Is timer within range"}
    F -- "Yes" --> G["Emit Red signal"]
    F -- "No" --> H["Emit Invalid state"]
```

### Approach
1. Evaluate discrete checkpoint conditions first: check if `timer` is exactly `0` to signal green.
2. Check the transition point where `timer` equals `30` to signal orange.
3. Use a chained relational check (`30 < timer <= 90`) to identify when the timer falls into the red interval.
4. Catch all remaining values (negative numbers, gaps between 0 and 30, and values above 90) using an `else` branch returning an invalid state.

### Detailed Code Analysis
The method begins with discrete value checks using `if timer == 0` and `elif timer == 30`. These handle distinct trigger points where immediate state transitions occur. Note that in standard Python runtime execution, the return identifiers (`Green`, `Orange`, `Red`, `Invalid`) must be defined as variables or string literals (`"Green"`, `"Orange"`, etc.) to avoid runtime lookup errors.

Next, Python's chained comparison operator `30 < timer <= 90` cleanly encapsulates the half-open interval `(30, 90]`. This avoids the need for a verbose compound statement joined by an `and` operator while retaining clarity.

Finally, the `else` block serves as a catch-all guard. Any timer state that does not conform to the predefined specifications (such as values from `1` through `29` or values strictly greater than `90`) falls through to return an invalid indicator.

### Code
```python
class Solution:
    def trafficSignal(self, timer: int) -> str:
        if timer == 0:
            return "Green"
        elif timer == 30:
            return "Orange"
        elif 30 < timer <= 90:
            return "Red"
        else:
            return "Invalid"
```

### Complexity
- **Time:** $O(1)$. The function executes a fixed sequence of at most three arithmetic comparisons, running in constant time regardless of input size.
- **Space:** $O(1)$. No auxiliary memory or dynamically allocated data structures are used.

## 🕵️‍♂️ Follow-up Questions (Optional)

1. **How would you scale this logic if the signal sequence repeats cyclically over time?**
   Use modular arithmetic: compute `normalized_timer = timer % total_cycle_time` at the entry point before passing it through the range evaluation logic.

2. **How can we make signal intervals dynamically configurable without modifying conditional code?**
   Store intervals as a list of interval rules or an interval search tree (e.g., tuples of `(start, end, color)`). This allows new timing configurations to be injected at runtime without altering core execution paths.