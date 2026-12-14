"""Default budgets of one agent phase run. One definition for the settings
(DEEP_AGENT_MAX_MODEL_CALLS, DEEP_AGENT_RECURSION_LIMIT) and for the agent's own configuration.

LangGraph's recursion limit counts super-steps, not paid calls (docs.langchain.com, graph API,
"Recursion limit"), and a model call that asks for tools costs about 6 of them, so the step limit
must stay at least 6 x the model-call limit + 3 for the model-call limit to be the one that ends a
run (docs/CONFIGURATION.md). The 6 was measured on this agent's middleware stack with one tool call per
reply; parallel tool calls cost fewer steps, so it is a safe minimum."""

DEFAULT_MAX_MODEL_CALLS = 80
DEFAULT_RECURSION_LIMIT = 500
