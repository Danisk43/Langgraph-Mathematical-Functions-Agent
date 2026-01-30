# LangGraph Mathematical Functions Agent

## How the LLM and Agent Work

### LLM Used
- **Gemini API** (`gemini-2.5-flash-lite`) - Handles general conversational queries.

### Agent Framework
- **LangGraph** - Used to create a state-based agent with nodes representing different functionalities.

### Flow
1. **Router Node**: Checks user query to determine if it's a math operation or general question.
2. **Math Agent Node**: Performs basic arithmetic (+, -, *, /) on two numbers.
3. **LLM Agent Node**: Calls Gemini API to answer general queries.
4. **Execution**: The agent dynamically routes queries to the appropriate node and returns a response.

## Code & Flow Explanation

### Dependencies & Setup
- Load environment variables and configure Gemini API.

### State Schema
- `AgentState` stores:
  - User query
  - Response
  - Routing information

### Math Functions
- Define simple arithmetic functions with error handling.

### LLM Function
- `ask_gemini(prompt)`: Sends queries to Gemini and returns the response.

### Nodes
1. **Router Node**:
   - Detects math keywords to decide routing.
2. **Math Agent Node**:
   - Parses numbers and computes results.
3. **LLM Agent Node**:
   - Queries Gemini for non-math questions.

### Graph Construction
- LangGraph nodes are added.
- Entry point is set.
- Edges are defined.
- Graph is compiled.

### Agent Loop
1. Waits for user input.
2. Invokes graph.
3. Prints the agent's response.
