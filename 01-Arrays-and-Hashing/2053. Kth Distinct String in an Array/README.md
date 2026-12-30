<h2><a href="https://leetcode.com/problems/kth-distinct-string-in-an-array">2053. Kth Distinct String in an Array</a></h2>

<p>A <strong>distinct string</strong> is a string that is present only <strong>once</strong> in an array.</p>

<p>Given an array of strings <code>arr</code>, and an integer <code>k</code>, return <em>the </em><code>k<sup>th</sup></code><em> <strong>distinct string</strong> present in </em><code>arr</code>. If there are <strong>fewer</strong> than <code>k</code> distinct strings, return <em>an <strong>empty string </strong></em><code>""</code>.</p>

<p>Note that the strings are considered in the <strong>order in which they appear</strong> in the array.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> arr = ["d","b","c","b","c","a"], k = 2
<strong>Output:</strong> "a"
<strong>Explanation:</strong>
The only distinct strings in arr are "d" and "a".
"d" appears 1<sup>st</sup>, so it is the 1<sup>st</sup> distinct string.
"a" appears 2<sup>nd</sup>, so it is the 2<sup>nd</sup> distinct string.
Since k == 2, "a" is returned. 
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> arr = ["aaa","aa","a"], k = 1
<strong>Output:</strong> "aaa"
<strong>Explanation:</strong>
All strings in arr are distinct, so the 1<sup>st</sup> string "aaa" is returned.
</pre>

<p><strong class="example">Example 3:</strong></p>

<pre><strong>Input:</strong> arr = ["a","b","a"], k = 3
<strong>Output:</strong> ""
<strong>Explanation:</strong>
The only distinct string is "b". Since there are fewer than 3 distinct strings, we return an empty string "".
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= k &lt;= arr.length &lt;= 1000</code></li>
	<li><code>1 &lt;= arr[i].length &lt;= 5</code></li>
	<li><code>arr[i]</code> consists of lowercase English letters.</li>
</ul>


---

# 🛍️ Kth-Distinct-String-in-an-Array | Explained

## Approach 1: Frequency Counting with Hash Map
### Intuition
Imagine a guest list at an event where people sign their names upon arrival. To find the unique guests in order of appearance, you first tally how many times each name appears across the entire log. Once everyone is accounted for, you read through the unique names in the order they first arrived and identify the $k$-th individual who only signed in once.

### Algorithm Visualized
```mermaid
graph TD
    A["Count frequencies of all strings"] --> B["Filter strings with count one"]
    B --> C{"Are there at least k strings"}
    C -- "No" --> D["Return None"]
    C -- "Yes" --> E["Return the kth distinct string"]
```

### Approach
1. **Count Frequencies**: Iterate through `arr` and record the frequency of each string inside a dictionary (`seen`). In modern Python (3.7+), dictionaries preserve key insertion order.
2. **Collect Distinct Strings**: Traverse the key-value pairs of `seen`. Any string with an occurrence count of exactly `1` is appended to the `dist` list.
3. **Verify and Retrieve**: Check if `dist` contains at least `k` elements. If not, exit early without a value. Otherwise, return the string at index `k - 1` (converting from 1-based to 0-based indexing).

### Detailed Code Analysis
The algorithm begins by initializing an empty dictionary `seen`. It scans every string `val` in `arr`, checking whether it has been encountered before. If it is new, its count is set to `1`; otherwise, its count is incremented. This tracks duplicate occurrences while preserving the original order of first appearance.

Next, an empty list `dist` is created. The code iterates through `seen.items()` to filter out strings with duplicates. Since Python dictionaries preserve insertion order, appending keys where `value == 1` guarantees that `dist` holds all distinct strings in the exact order they first appeared in `arr`.

Finally, the code checks whether the total number of distinct strings in `dist` is less than `k`. If `len(dist) < k`, a bare `return` statement triggers, evaluating to `None`. If sufficient distinct strings exist, `dist[k - 1]` accesses and returns the target string.

### Code
```python
class Solution:
    def kthDistinct(self, arr: list[str], k: int) -> str:
        n = len(arr)
        seen = {}
        for val in arr:
            if val not in seen:
                seen[val] = 1
            else:
                seen[val] += 1
            
        dist = []
        for key, value in seen.items():
            if value == 1:
                dist.append(key)
            
        if len(dist) < k:
            return 

        return dist[k - 1]
```

### Complexity
- **Time:** $O(N \cdot L)$, where $N$ is the number of elements in `arr` and $L$ is the maximum length of a string. Hashing and comparing strings takes $O(L)$ time. Traversing `arr` takes $O(N \cdot L)$, and iterating through the dictionary items takes $O(U \cdot L)$ where $U \le N$ is the number of unique strings.
- **Space:** $O(N \cdot L)$, required to store the unique string keys and their frequency counts in `seen`, as well as maintaining distinct elements inside `dist`.

---

## 🕵️‍♂️ Follow-up Questions
1. **How can you avoid allocating memory for the separate `dist` array?**
   Instead of storing distinct elements in `dist`, iterate through `arr` a second time after building `seen`. Whenever an element with `seen[val] == 1` is encountered, decrement `k` by 1. When `k` reaches 0, return that string immediately.
2. **How does this solution behave in languages without ordered hash maps?**
   In languages like C++ (`std::unordered_map`) or Java (`HashMap`), dictionary iteration does not guarantee insertion order. To maintain compatibility across all runtimes, the second pass must iterate over the original array `arr` rather than map entries.