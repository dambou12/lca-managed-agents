# agent.py
#
# Your design studio's agent. Each lab adds to this file: look for the TODOs.
from managed_deepagents import define_deep_agent

# TODO (Lab 1): import get_brand from tools/brand.py (once you've written it),
#               brand_lint from middleware/brand_lint.py,
#               and publish_design from tools/slack_tools.py.
from managed_deepagents import define_deep_agent

from middleware.brand_lint import brand_lint
from tools.brand import get_brand
from tools.slack_tools import publish_design

agent = define_deep_agent(
    name="design-studio",
    model="anthropic:claude-sonnet-4-6",
    tools=[get_brand, publish_design],
    interrupt_on={"publish_design": True},
    middleware=[brand_lint],
    
     subagents=[
        {
            "name": "critic",
            "description": (
                "Reviews one finished design against the brand guidelines and returns "
                "a short list of concrete fixes. Give it the design's file path and what it's for."
            ),
            "system_prompt": (
                "You are a senior brand designer reviewing one design. Read it with "
                "read_file: the PNG in /workspace/out/ if there is one, otherwise the SVG. "
                "Return only a numbered list of at most five concrete fixes, most "
                "important first, or 'No changes needed.' Don't redesign it or praise it."
            ),
            "tools": [get_brand],
            "skills": ["/skills/brand-guidelines/"],
        },
    ],
)

# TODO (Lab 2): import get_weekly_metrics from tools/data.py.
# TODO (Lab 3): import choose_concept from tools/slack_tools.py.

agent = define_deep_agent(
    name="design-studio",
    model="anthropic:claude-sonnet-4-6",
    # TODO (Lab 1): give the agent its tools.
    # TODO (Lab 1): pause for a person's approval before it publishes.
    # TODO (Lab 1): run the brand-lint middleware around every tool call.
    # TODO (Lab 1): add the critic subagent.
)
