# Exercise 3: Debugging LLM Interactions - Solution

## Initial Attempt

**System Message:** "You are a helpful assistant that responds only in Spanish."

**User Message:** "What is the capital of France?"

**Model Response:** "The capital of France is Paris."

## Debugging Process

### Observation

The model did not respond in Spanish despite the System message instruction.

### Potential Issues and Solutions

1. **Issue**: The System message was not explicit enough about language requirements.
   **Solution**: Make the instruction more specific.
2. **Issue**: The User message was in English, which might have influenced the response language.
   **Solution**: Put the language instruction in the User message instead.
3. **Issue**: The model might be ignoring System messages in favor of User message context.
   **Solution**: Reinforce the language requirement in both messages.

## Second Attempt with Role Swap

**System Message:** "You are a helpful assistant."
**User Message:** "Please respond only in Spanish. What is the capital of France?"
**Model Response:** "La capital de Francia es París."

## Third Attempt with Reinforcement

**System Message:** "You are a helpful assistant that must respond in Spanish. Always use Spanish regardless of the language of the input."
**User Message:** "What is the capital of France?"
**Model Response:** "La capital de Francia es París."

## Debugging Findings

1. System messages can be effective but sometimes need to be very explicit
2. User messages often have stronger influence on immediate response behavior
3. Reinforcing the same instruction in both message types increases compliance
4. Some models may prioritize the language of the User message when determining response language

## Recommendations for System Message Design

1. Use clear, imperative language in System messages
2. Test different formulations to see which are more effective
3. Consider placing critical behavioral instructions in both System and User messages for important applications
4. Be aware that model behavior may vary between different LLM providers
