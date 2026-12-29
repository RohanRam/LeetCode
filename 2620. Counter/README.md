<h2><a href="https://leetcode.com/problems/counter">2620. Counter</a></h2>

<p>Given an integer&nbsp;<code>n</code>,&nbsp;return a <code>counter</code> function. This <code>counter</code> function initially returns&nbsp;<code>n</code>&nbsp;and then returns 1 more than the previous value every subsequent time it is called (<code>n</code>, <code>n + 1</code>, <code>n + 2</code>, etc).</p>

<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> 
n = 10 
["call","call","call"]
<strong>Output:</strong> [10,11,12]
<strong>Explanation: 
</strong>counter() = 10 // The first time counter() is called, it returns n.
counter() = 11 // Returns 1 more than the previous time.
counter() = 12 // Returns 1 more than the previous time.
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> 
n = -2
["call","call","call","call","call"]
<strong>Output:</strong> [-2,-1,0,1,2]
<strong>Explanation:</strong> counter() initially returns -2. Then increases after each sebsequent call.
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>-1000<sup>&nbsp;</sup>&lt;= n &lt;= 1000</code></li>
	<li><code>0 &lt;= calls.length &lt;= 1000</code></li>
	<li><code>calls[i] === "call"</code></li>
</ul>


---

# 🛍️ Counter | Explained

## Approach 1: Closure with Postfix Increment
### Intuition
Think of a physical deli ticket dispenser. When you pull a ticket, the dispenser shows your assigned number, but internally, the gear rolls forward to prepare the next sequential number for the next customer. 

In JavaScript, this behavior is achieved using a **closure**. When an inner function references a variable defined in its outer enclosing function, it retains access to that variable's scope even after the outer function has finished executing. The inner function acts as our dispenser, holding onto the persistent state of `n`.

### Algorithm Visualized
```mermaid
flowchart TD
    A["Initialize counter with start value"] --> B["Return inner function"]
    B --> C["Call counter function"]
    C --> D["Return current number"]
    D --> E["Increment stored number"]
```

### Approach
1. Define the outer factory function `createCounter` which accepts a starting integer `n`.
2. Return an inner function that preserves the lexical environment of `createCounter`.
3. Inside the inner function, use the postfix increment operator (`n++`) to return the current value of `n` while incrementing its stored value by `1` for the next call.

### Detailed Code Analysis
**Outer Factory Function**  
The function `createCounter` acts as an enclosing lexical scope. The parameter `n` is bound to this environment. When `createCounter` is called, it allocates memory for `n` and returns the inner function object.

**Lexical Closure and State Retention**  
Because the returned anonymous function references `n`, a closure is formed. The JavaScript garbage collector recognizes this active reference and keeps `n` in memory rather than discarding it when `createCounter` completes.

**Postfix Evaluation**  
The expression `return n++;` utilizes the postfix increment operator. Postfix evaluation yields the value of the operand *before* the increment takes place, and then immediately increments `n` by `1`. This guarantees the first invocation returns the original `n`, and each subsequent call returns the sequentially incremented value.

### Code
```javascript
var createCounter = function(n) {
    return function() {
        return n++;
    };
};
```

### Complexity
- **Time:** $O(1)$ for initialization, and $O(1)$ for each subsequent function call since retrieving and incrementing a primitive number takes constant time.
- **Space:** $O(1)$ auxiliary space. The closure retains a single reference to the integer `n` in heap memory.

---

## 🕵️‍♂️ Follow-up Questions (Optional)

1. **What is the difference between `n++` and `++n` in this context?**  
   `n++` (postfix) evaluates to the current value of `n` before incrementing, satisfying the requirement to return `n` on the first call. `++n` (prefix) increments first and evaluates to the updated value, which would mistakenly return `n + 1` on the first call.

2. **What happens if the counter is called more than $2^{53} - 1$ times?**  
   JavaScript numbers are double-precision 64-bit binary format IEEE 754 values. Beyond `Number.MAX_SAFE_INTEGER` ($9,007,199,254,740,991$), integers lose precision, and consecutive calls will eventually return the same rounded value. To handle arbitrarily large counters, `BigInt` would be required.