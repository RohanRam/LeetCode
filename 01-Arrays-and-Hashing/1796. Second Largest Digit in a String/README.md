<h2><a href="https://leetcode.com/problems/second-largest-digit-in-a-string">1796. Second Largest Digit in a String</a></h2>

<p>Given an alphanumeric string <code>s</code>, return <em>the <strong>second largest</strong> numerical digit that appears in </em><code>s</code><em>, or </em><code>-1</code><em> if it does not exist</em>.</p>

<p>An <strong>alphanumeric</strong><strong> </strong>string is a string consisting of lowercase English letters and digits.</p>

<p>&nbsp;</p>
<p><span class="float-right -my-0.5 ml-2 inline-flex select-none items-center" data-example-lang-controls=""><span role="group" class="inline-flex h-6 items-center rounded-sd-md bg-sd-muted p-0.5" data-example-lang-toggle=""><button type="button" aria-pressed="true" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-sd-border bg-sd-background text-sd-foreground">Original</button><button type="button" aria-pressed="false" class="h-5 max-w-[10rem] truncate whitespace-nowrap rounded-sd-sm border px-2 text-xs font-normal leading-none border-transparent text-sd-muted-foreground hover:text-sd-foreground">Python3</button></span></span><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> s = "dfa12321afd"
<strong>Output:</strong> 2
<strong>Explanation:</strong> The digits that appear in s are [1, 2, 3]. The second largest digit is 2.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> s = "abc1111"
<strong>Output:</strong> -1
<strong>Explanation:</strong> The digits that appear in s are [1]. There is no second largest digit. 
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>1 &lt;= s.length &lt;= 500</code></li>
	<li><code>s</code> consists of only lowercase English letters and digits.</li>
</ul>


---

# 🛍️ Second-Largest-Digit-in-a-String | Explained

## Approach 1: Unique Digit Set with Maximum Removal
### Intuition
Imagine collecting raffle tickets from a mixed pile of letters and numbers. You only care about unique digits, so whenever you encounter a number you haven't seen before, you drop it into a bucket. If you end up with fewer than two unique numbers, finding a runner-up is impossible. Otherwise, you simply discard the highest winning ticket from the bucket; the largest ticket left behind is naturally your second-highest winner.

### Algorithm Visualized
```mermaid
flowchart TD
    A["Iterate through characters in string"] --> B["Add numeric digits to set"]
    B --> C{"Set size at least two"}
    C -- "No" --> D["Return negative one"]
    C -- "Yes" --> E["Remove maximum digit"]
    E --> F["Return new maximum digit"]
```

### Approach
1. **Filter and Collect:** Traverse the string character by character. If a character is a numeric digit, cast it to an integer and insert it into a hash set. The set automatically discards duplicates.
2. **Validate Threshold:** Check the cardinality of the set. If it holds fewer than two items, no second-largest digit can exist, so return `-1`.
3. **Extract Second-Largest:** Find the current maximum using `max()`, remove it from the set, and find the maximum of the remaining digits.

### Detailed Code Analysis
The algorithm begins by initializing an empty set named `dig` to collect unique numerical values. As the loop iterates through each character `i` in the string `s`, it checks whether `i` is present in the string `'0123456789'`. Valid digit characters are converted to integers using `int(i)` and inserted into `dig`.

After scanning the entire input string, the code checks `len(dig) < 2`. If there are zero or only one unique digit, it is impossible to have a second-highest value, so the function promptly returns `-1`.

Finally, when at least two unique digits exist, `max(dig)` retrieves the absolute largest value in the set. Calling `dig.remove(...)` purges this value. The subsequent `max(dig)` call then identifies and returns the largest remaining value, which is guaranteed to be the second-largest digit from the original string.

### Code
```python
class Solution:
    def secondHighest(self, s: str) -> int:
        dig = set()
        for i in s:
            if i in '0123456789':
                dig.add(int(i))
        
        if len(dig) < 2:
            return -1
        dig.remove(max(dig))
        return max(dig)
```

### Complexity
- **Time:** $O(N)$, where $N$ is the length of string `s`. Iterating through `s` takes linear time. Because digits are restricted to `0-9`, the set contains at most 10 elements. Operations like `max()` and `remove()` on a set of size $\le 10$ execute in $O(1)$ constant time.
- **Space:** $O(1)$ auxiliary space. The hash set stores at most 10 unique integer digits regardless of how large the input string becomes.

## 🕵️‍♂️ Follow-up Questions
1. **Can this be solved in a single pass without extra memory allocations?**  
   Yes. Instead of storing digits in a set, maintain two integer variables, `largest = -1` and `second = -1`. In one pass over `s`, parse each digit and update the two variables using standard running-maximum logic.

2. **Why is checking `i in '0123456789'` or `i.isdigit()` preferred over `try/except int(i)`?**  
   Exception handling (`try/except`) in Python carries substantial runtime overhead when exceptions are thrown frequently, which happens whenever a non-digit character appears in the string. Direct condition checks run significantly faster.