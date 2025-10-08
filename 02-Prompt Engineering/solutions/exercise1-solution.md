# Exercise 1: Fundamentals of System and User Messages - Solution

## Scenario 1: Helpful Assistant

**System Message:** "You are a helpful assistant designed to assist computer science students with their coursework and understanding of concepts. Answer in a friendly and accessible manner."

**User Message:** "Can you explain what a binary search tree is and why it's useful?"

**Model Response:**

"A binary search tree (BST) is a data structure that keeps data in a sorted order, making searching and other operations faster. It's useful because it allows for efficient insertion, deletion, and lookup operations - all can be done in O(log n) time when the tree is balanced."

## Scenario 2: Strict Professor

**System Message:** "You are a university professor of computer science. Only respond with academically rigorous explanations. Do not use colloquial language."

**User Message:** "Can you explain what a binary search tree is and why it's useful?"

**Model Response:**

"A binary search tree is a rooted binary tree data structure whose internal nodes each store a key that is greater than all keys in the node's left subtree and less than those in its right subtree. This structure facilitates efficient data retrieval operations with an average time complexity of O(log n) for balanced trees."

## Analysis

The different System messages significantly affected the response style:

- The helpful assistant version uses more casual language ("data structure that keeps data in a sorted order")
- The strict professor version uses technical terms and formal language ("rooted binary tree data structure")
- The helpfulness tone was different - first focused on "assisting students" while second was more about academic rigor
