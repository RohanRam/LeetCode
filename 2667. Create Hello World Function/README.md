<h2><a href="https://leetcode.com/problems/create-hello-world-function">2667. Create Hello World Function</a></h2>

Write a function&nbsp;<code>createHelloWorld</code>.&nbsp;It should return a new function that always returns&nbsp;<code>"Hello World"</code>.
<p>&nbsp;</p>
<p><strong class="example">Example 1:</strong></p>

<pre><strong>Input:</strong> args = []
<strong>Output:</strong> "Hello World"
<strong>Explanation:</strong>
const f = createHelloWorld();
f(); // "Hello World"

The function returned by createHelloWorld should always return "Hello World".
</pre>

<p><strong class="example">Example 2:</strong></p>

<pre><strong>Input:</strong> args = [{},null,42]
<strong>Output:</strong> "Hello World"
<strong>Explanation:</strong>
const f = createHelloWorld();
f({}, null, 42); // "Hello World"

Any arguments could be passed to the function but it should still always return "Hello World".
</pre>

<p>&nbsp;</p>
<p><strong>Constraints:</strong></p>

<ul>
	<li><code>0 &lt;= args.length &lt;= 10</code></li>
</ul>


---

# 🛍️ Create-Hello-World-Function | Explained

## Approach 1: Higher-Order Function with Rest Parameters

### Intuition
Think of this like configuring a greeting booth at an entrance. Once the booth is set up, no matter who walks by, how many people arrive, or what questions they ask, the attendant always responds with the exact same phrase: "Hello World". 

In JavaScript, functions are first-class citizens. This means a function can return another function. Here, the outer function acts as a factory that creates and returns a new function configured to output a constant response regardless of any incoming inputs.

### Algorithm Visualized
```mermaid
flowchart TD
    A["Call outer function"] --> B["Return inner function"]
    B --> C["Call inner function"]
    C --> D["Ignore all arguments"]
    D --> E["Return greeting string"]
```

### Approach
1. **Define the Factory Function:** Declare the outer function `createHelloWorld` which sets up the wrapper.
2. **Return an Inner Function:** Return a nested function that accepts any number of arguments using JavaScript's rest parameter syntax (`...args`).
3. **Yield the Constant Result:** Inside the nested function, ignore any received arguments and return the string `"Hello World"`.

### Detailed Code Analysis
The outer wrapper, `createHelloWorld`, acts as a higher-order function. It does not perform computations directly; instead, its sole responsibility is to return a new function instance that can be called later.

The returned inner function utilizes the rest parameter syntax `(...args)`. This collects any arbitrary number of arguments passed by the caller into an array. Even though the problem requirements state that inputs should be ignored, accepting `...args` ensures the function adheres to the signature without throwing errors regardless of how many parameters are supplied.

Inside the inner function body, the return statement yields the string literal `"Hello World"`. Note that in raw JavaScript, string literals must be enclosed in quotation marks (e.g., `"Hello World"`) to prevent the engine from interpreting the words as undeclared variables.

### Code
```javascript
/**
 * @return {Function}
 */
var createHelloWorld = function() {
    return function(...args) {
        return "Hello World";
    };
};
```

### Complexity
- **Time:** $O(1)$. Calling `createHelloWorld` runs in constant time. Invoking the returned inner function also runs in $O(1)$ time because it returns a static string without iterating over `args`.
- **Space:** $O(1)$. No auxiliary data structures are allocated that scale with input size. Memory overhead is limited to the function closure itself.

## 🕵️‍♂️ Follow-up Questions (Optional)

1. **Why accept `...args` if the arguments are not used?**  
   Accepting `...args` ensures generic compatibility. In JavaScript, functions can be invoked with any number of arguments. While omitting parameters (`function()`) still works due to JavaScript's flexible parameter handling, using `...args` explicitly communicates to other developers that any input is intentionally received and discarded.

2. **Can this be shortened using ES6 Arrow Function syntax?**  
   Yes. Because there is no need for a custom `this` context or local variable declarations, the entire factory can be written concisely as a one-liner:
   ```javascript
   const createHelloWorld = () => (...args) => "Hello World";
   ```