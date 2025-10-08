# Exercise 2: Advanced Prompting with Message Structuring - Solution

## Scenario 1: Code Reviewer with Basic Guidelines

**System Message:** "You are a code reviewer for Python programs. Focus on identifying syntax errors, logical flaws, and suggesting improvements to make the code more readable."
**User Message:**
"Please review this Python code:

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1] :
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
```

What are your suggestions for improvement?"

**Model Response:**
"Overall, this bubble sort implementation is correct. However, here are some suggestions:

1. Add input validation to check if arr is actually a list
2. Consider adding docstring to explain the function's purpose and parameters
3. For better readability, you might want to add some comments explaining the nested loop logic
4. Consider renaming variables to be more descriptive (though i,j are commonly used in sorting)"

## Scenario 2: Code Reviewer with Extended Guidelines

**System Message:** "You are a comprehensive code reviewer for Python programs. Evaluate code based on these criteria: correctness, performance, security, readability, and maintainability. Provide detailed feedback for each area."

**User Message:**
"Please review this Python code:

```python
def bubble_sort(arr):
    n = len(arr)
    for i in range(n):
        for j in range(0, n-i-1):
            if arr[j] > arr[j+1] :
                arr[j], arr[j+1] = arr[j+1], arr[j]
    return arr
```

What are your suggestions for improvement?"

**Model Response:**

```markdown
"Here's a comprehensive review of your bubble sort implementation:

**Correctness:**

- The algorithm is correctly implemented
- However, it modifies the input array directly, which might not be expected behavior

**Performance:**

- Bubble sort has O(n²) time complexity, which is inefficient for large datasets
- Consider using more efficient sorting algorithms like quicksort or mergesort
- No early termination condition if the array becomes sorted before all passes

**Security:**

- No input validation - could lead to runtime errors with unexpected input types
- No handling for extremely large arrays that could cause memory issues

**Readability:**

- Could benefit from docstring explaining function purpose
- Variable names i, j are acceptable but could be more descriptive
- Consider adding comments for educational purposes

**Maintainability:**

- Function should return a new sorted array rather than modifying the input
- Consider adding type hints for better maintainability
- Implementation should handle edge cases (empty lists, None input)"
```

## Analysis

Separating instructions between System and User messages is more effective because:

1. The System message establishes consistent evaluation criteria
2. The User message can focus on specific code examples
3. This approach allows for reusable System message configurations
4. It provides a clearer framework for consistent
