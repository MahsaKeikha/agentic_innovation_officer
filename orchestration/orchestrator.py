from AGENTS import scouting_agent, opportunity_agent, experiment_agent, portfolio_agent, governance_agent
def run(ctx): return [a.run(ctx) for a in [scouting_agent,opportunity_agent,experiment_agent,portfolio_agent,governance_agent]]
