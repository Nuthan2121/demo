# Understanding System and User Messages in LLM Interactions

## Lesson Overview

This lesson is designed to help you understand the critical role of System and User messages in Large Language Model (LLM) interactions. You will explore how these message types influence model behavior and responses through hands-on exercises.

## Learning Objectives

By the end of this lesson, students should be able to:

1. Differentiate between System and User messages in LLM interactions
2. Understand how System messages set the context and behavior for LLMs
3. Recognize how User messages provide the actual queries or prompts
4. Apply advanced prompting techniques using proper message structuring
5. Debug LLM interactions by examining the effects of different message types
6. Design practical applications that leverage System messages effectively

## Exercises

### Exercise 1: Fundamentals of System and User Messages

**Objective:** Understand the basic roles of System and User messages.

**Instructions:**

1. Create an LLM interaction where the System message sets the model to be a helpful assistant.
2. Send a User message asking for explanation of a computer science concept.
3. Record the response.
4. Modify the System message to make the model act as a strict professor who only answers in academic language.
5. Send the same User message again.
6. Compare the responses and analyze how the System message changed the tone and content.

**Questions to Consider:**

- How did the different System messages affect the model's response style?
- What happens if you change the System message in the middle of a conversation?
- Can User messages override System message directives?

### Exercise 2: Advanced Prompting with Message Structuring

**Objective:** Apply advanced prompting techniques by separating concerns between System and User messages.

**Instructions:**

1. Design a System message that sets the model as a code reviewer with specific guidelines.
2. Create a User message with a code snippet that needs review.

   ```python
   def get_user_info(user_id):
       # In a real-world scenario, this would fetch data from a database
       if user_id == 1:
           return {"name": "Alice", "email": "alice@example.com"}
       else:
           return None

   def display_user_profile(user_id):
       user = get_user_info(user_id)
       print(f"User Name: {user['name']}")
       print(f"Email: {user['email']}")

   # Example usage:
   display_user_profile(2)
   ```

3. Analyze the model's feedback based on the System message directives.
4. Modify the System message to include additional review criteria (e.g., performance, security, readability).
5. Send the User message again with the same code snippet but change only the System message.
6. Compare how the different System messages resulted in different feedback patterns.

**Questions to Consider:**

- Is it more effective to put all instructions in the User message or to separate them between System and User?
- How can System messages be used to create specialized agents?
- What are the limitations of System messages in controlling model behavior?

### Exercise 3: Debugging LLM Interactions

**Objective:** Learn to debug LLM behavior by examining message effects.

**Instructions:**

1. Create an LLM interaction with a System message that should make the model respond in Spanish.
2. Send a User message in English asking for a simple translation.
3. If the model doesn't respond in Spanish, determine whether the issue is with the System message or User message.
4. Try swapping the roles (put the language instruction in the User message instead).
5. Debug why the model might not be following the System message by trying different approaches.
6. Document your debugging process and findings.

**Questions to Consider:**

- How can you determine when a System message is being ignored?
- What are common reasons for System messages not taking effect?
- How do System and User messages interact in complex scenarios?

### Exercise 4: Practical Applications with Different System Messages

**Objective:** Implement practical applications showcasing various System message effects.

**Instructions:**

1. Choose a specific domain (e.g., medical diagnosis, legal advice, financial planning).
2. Create a System message that positions the model as an expert in that domain.
3. Design relevant User messages for that domain.
4. Record the responses and evaluate if they align with expert knowledge.
5. Create a different System message positioning the model as a beginner learning about the domain.
6. Send the same User messages and compare responses.
7. Design a third System message that makes the model a teacher explaining concepts to students.
8. Compare all three approaches and document the differences.

**Questions to Consider:**

- How do different System messages affect the model's apparent expertise?
- In what scenarios is it important to have accurate System messages?
- What ethical considerations arise when designing System messages for different roles?
