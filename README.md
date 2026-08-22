# Agentic Innovation Officer (F29)

A multi-agent reference implementation for enterprise innovation strategy and innovation-portfolio management. The system separates technology and market scouting, opportunity framing, experiment design, portfolio reasoning, and governance into specialist agents supported by dedicated skills, tools, memory, evaluation, and observability layers.

F29 is designed for innovation teams, R&D organizations, corporate strategy groups, venture studios, research programs, and engineering teams that need a structured way to move from weak signals to testable opportunities without confusing exploration with authorization.

It is a decision-support architecture. It does not autonomously approve investments, launch products, commit budgets, enter partnerships, alter production systems, or replace accountable innovation, technical, financial, legal, security, compliance, or executive review.

## What the system does

Innovation work often fails at the handoff between sensing and execution. Organizations collect trends but do not translate them into opportunities, create ideas without explicit evidence, run experiments without decision criteria, or accumulate pilots without managing them as a portfolio.

F29 models innovation as a staged evidence-building process:

```text
signals -> opportunities -> experiments -> portfolio decisions -> governance review
```

The system can be used to organize:

- technology, market, customer, regulatory, and ecosystem signals
- opportunity hypotheses
- strategic relevance and uncertainty
- experiments and learning objectives
- success and stop criteria
- evidence produced by experiments
- portfolio balance and resource questions
- risk and governance requirements
- recommendations for accountable human decision makers

## Multi-agent architecture

```text
signals + strategic context
           |
           v
      Scouting Agent
           |
           v
    Opportunity Agent
           |
           v
     Experiment Agent
           |
           v
     Portfolio Agent
           |
           v
    Governance Agent
           |
           v
  human review / decision
```

The architecture is intentionally sequential at the conceptual level. A signal should not become a funded initiative simply because it sounds promising. Each stage adds a different kind of reasoning and evidence.

`orchestration/orchestrator.py` coordinates the specialist agents. Reusable domain reasoning lives in `SKILLS/`, workflow utilities live in `TOOLS/`, shared state lives under `memory/`, and execution traces are supported under `observability/`.

## Agents

| Agent | Primary responsibility | Key question |
|---|---|---|
| Scouting Agent | Detect and organize relevant external or internal signals | What changed, and why might it matter? |
| Opportunity Agent | Convert signals into explicit opportunity hypotheses | What problem, user, capability, or strategic opening is worth exploring? |
| Experiment Agent | Design bounded tests that reduce important uncertainty | What is the cheapest credible way to learn whether the hypothesis holds? |
| Portfolio Agent | Compare initiatives and reason about balance, overlap, uncertainty, and resource pressure | How should the organization view this opportunity relative to the rest of the portfolio? |
| Governance Agent | Identify approval, risk, policy, compliance, and escalation requirements | What must be reviewed before this moves to a more consequential stage? |

The agents are deliberately specialized. Scouting is not allowed to silently become investment approval, and experiment results are not automatically interpreted as authorization to scale.

## Skills layer

The `SKILLS/` directory separates reusable innovation reasoning from agent identity:

```text
SKILLS/
├── signal_analysis.py
├── opportunity_framing.py
├── experiment_design.py
├── portfolio_reasoning.py
└── governance_design.py
```

This separation is useful when adapting the architecture. For example, a healthcare innovation program can replace generic opportunity framing with a regulated-health version while preserving the orchestration pattern.

### Signal analysis

Supports structured interpretation of weak or strong signals. A signal should retain its source, date, context, confidence, and relevance rather than becoming an unsupported trend claim.

### Opportunity framing

Transforms observations into a testable opportunity statement. Good opportunity framing distinguishes the observed evidence from the hypothesis being proposed.

### Experiment design

Turns uncertainty into a bounded learning plan. Experiments should specify the assumption under test, method, evidence to collect, success criteria, stop criteria, cost or resource boundary, and owner.

### Portfolio reasoning

Supports comparison across initiatives instead of evaluating each project in isolation. Useful dimensions include strategic fit, expected value, evidence strength, uncertainty, time horizon, dependencies, resource demand, and downside exposure.

### Governance design

Maps an initiative to the reviews and approvals it requires. Governance should scale with consequence: a desk-research experiment and a customer-facing regulated pilot should not have the same release path.

## Tools layer

F29 includes explicit tools for managing the objects created by the innovation workflow:

```text
TOOLS/
├── signal_registry.py
├── opportunity_canvas.py
├── experiment_backlog.py
├── portfolio_matrix.py
└── approval_gate.py
```

### Signal registry

Maintains structured signals so scouting output remains traceable. Production extensions should preserve source provenance, timestamps, confidence, and ownership.

### Opportunity canvas

Provides a common structure for opportunity hypotheses. A useful canvas can include problem, target user or business unit, strategic fit, evidence, assumptions, alternatives, expected value, risks, and unresolved questions.

### Experiment backlog

Separates proposed experiments from approved execution. This is important because generating an experiment idea should not create operational authority to run it.

### Portfolio matrix

Supports cross-initiative comparison. It can be extended with deterministic scoring, scenario analysis, dependency maps, resource constraints, and strategic-horizon views.

### Approval gate

Represents the boundary between analytical recommendation and consequential action. In production, connect this concept to authenticated human approvers and organization-specific policy rather than treating a software flag as sufficient authority.

## End-to-end workflow

A typical F29 workflow is:

1. Collect candidate signals from approved evidence sources.
2. Register each signal with provenance and confidence.
3. Analyze strategic relevance without overstating weak evidence.
4. Convert promising signals into explicit opportunity hypotheses.
5. Identify the most important assumptions and uncertainties.
6. Design bounded experiments that can reduce those uncertainties.
7. Add approved experiments to the experiment backlog.
8. Compare opportunities and experiments at portfolio level.
9. Apply governance requirements based on risk and consequence.
10. Present recommendations and unresolved questions to accountable humans.
11. Record decisions and feed resulting evidence back into the system.

This creates a learning loop rather than a one-way idea funnel.

## Quick start

The repository includes a runnable entry point:

```bash
python run.py
```

The example implementation under `examples/example.py` can be used to study the expected invocation pattern.

For development, install the project dependencies defined in `pyproject.toml`, then run the example, tests, and evaluation components appropriate to your environment.

The current repository is intentionally compact. Treat it as an architectural reference and extension base rather than assuming every enterprise integration is already implemented.

## Inputs

A useful innovation case should provide enough context for the agents to distinguish evidence from hypothesis. Depending on the deployment, inputs may include:

- strategic priorities
- technology or scientific signals
- market changes
- customer observations
- competitor moves
- regulatory changes
- internal capability gaps
- research findings
- existing portfolio initiatives
- resource constraints
- known risks
- source references

Production systems should use explicit schemas and reject malformed or provenance-free evidence where appropriate.

## Outputs

Useful structured outputs include:

- signal records
- opportunity canvases
- assumption lists
- experiment proposals
- experiment backlog entries
- learning summaries
- portfolio comparisons
- risk and governance requirements
- recommendation packages
- approval or escalation status

Every consequential recommendation should remain traceable to the evidence and assumptions that produced it.

## Memory and state

`memory/store.py` provides the repository's shared state layer. In a production system, state should be scoped by program, business unit, portfolio, initiative, and experiment so evidence does not leak across unrelated decisions.

A mature state model should retain:

- artifact identifiers and versions
- source provenance
- assumptions
- decisions
- experiment results
- superseded hypotheses
- reviewer comments
- approval events
- timestamps

Innovation memory should preserve failed experiments as well as successes. Otherwise the system will repeatedly rediscover ideas that the organization has already tested.

## Evidence discipline

F29 should distinguish clearly among:

1. **Signal**: an observed change or piece of evidence.
2. **Interpretation**: why the signal might matter.
3. **Opportunity hypothesis**: a proposed value-creation possibility.
4. **Assumption**: something that must be true for the opportunity to work.
5. **Experiment evidence**: information produced by a bounded test.
6. **Decision**: an accountable human choice about what happens next.

The system should not convert one category into another without evidence.

It must not invent market adoption, customer demand, technical feasibility, regulatory approval, partner interest, experiment results, financial returns, or executive sponsorship.

## Experiment governance

Experiments are useful only when they are bounded and interpretable. Each consequential experiment should define:

- hypothesis
- uncertainty being reduced
- method
- participant or system scope
- required data
- success criteria
- failure or stop criteria
- time boundary
- cost boundary
- safety and compliance requirements
- owner
- approval status

Experiments involving people, production systems, regulated activities, sensitive data, security controls, external communications, or material spending require the corresponding professional and organizational approvals before execution.

## Portfolio management

The portfolio agent exists because individually attractive initiatives can collectively create a poor innovation portfolio.

Portfolio review can consider:

- strategic alignment
- evidence maturity
- expected value
- technical uncertainty
- market uncertainty
- regulatory uncertainty
- time to learning
- time to impact
- resource consumption
- shared dependencies
- concentration risk
- option value
- duplication

Scores should not be treated as objective truth. If numerical scoring is added, definitions and weighting should be explicit and reviewed by humans.

## Governance and human authority

The governance agent and approval gate separate analysis from authorization.

F29 must not autonomously:

- approve innovation budgets
- commit company resources
- sign vendor or partner agreements
- launch customer-facing pilots
- deploy experimental technology to production
- conduct human-subject research without required approval
- override security or privacy controls
- make regulatory determinations
- approve intellectual-property strategy
- terminate employees or teams based on portfolio analysis
- represent an experiment as successful without evidence

Accountable leaders remain responsible for funding, staffing, partnerships, pilots, launches, compliance, and portfolio decisions.

## Risk and escalation

Innovation uncertainty is expected, but uncertainty is not permission to ignore risk. Escalate when an initiative may affect:

- physical safety
- patient or user welfare
- privacy or sensitive data
- cybersecurity
- employment
- regulated products or services
- financial reporting
- intellectual property
- public claims
- contractual commitments
- material capital allocation

The appropriate domain expert should review the initiative before it moves forward.

## Observability

`observability/tracing.py` provides the foundation for execution tracing. A production implementation should record:

- workflow and initiative identifiers
- agent execution state
- inputs and source versions
- generated artifacts
- model and configuration version
- tool calls
- failures and retries
- experiment status changes
- recommendation changes
- reviewer actions
- approval events

Observability is especially important in innovation because the reasoning and evidence evolve over time.

## Benchmarks and evaluation

The repository includes:

```text
benchmarks/cases.json
evals/evaluate.py
```

Evaluation should test more than whether the system produces fluent ideas. Useful dimensions include:

- signal-to-source traceability
- unsupported-claim rate
- quality of opportunity framing
- assumption identification
- experiment falsifiability
- quality of success and stop criteria
- portfolio consistency
- risk detection
- governance compliance
- sensitivity to contradictory evidence

Strong benchmark sets should contain weak signals, hype-driven opportunities, conflicting evidence, infeasible experiments, duplicated portfolio initiatives, and high-risk cases that should be escalated.

## Failure behavior

The system should fail visibly when evidence or authority is insufficient. Appropriate states include:

```text
SOURCE REQUIRED
INSUFFICIENT EVIDENCE
ASSUMPTION UNTESTED
EXPERIMENT NOT APPROVED
RISK REVIEW REQUIRED
PORTFOLIO CONFLICT
HUMAN DECISION REQUIRED
```

A missing fact should not be replaced by a confident narrative. A failed experiment should update the opportunity hypothesis rather than be rationalized away.

## CI and engineering structure

The repository includes a GitHub Actions workflow under `.github/workflows/ci.yml` and project configuration in `pyproject.toml`. When extending the implementation, CI should cover syntax and import integrity, unit tests, workflow tests, evaluation fixtures, governance tests, and regression cases for previously observed failures.

## Extending F29

Common extensions include:

- external signal ingestion
- patent and publication scouting
- customer-discovery workflows
- horizon scanning
- scenario planning
- technology-readiness assessment
- deterministic portfolio scoring
- budget and capacity constraints
- dependency graphs
- experiment result ingestion
- innovation accounting metrics
- IP review agents
- regulatory review agents
- venture-studio workflows
- stage-gate or horizon-specific governance

Keep extensions modular. New agents should have a narrow responsibility, minimal tool permissions, explicit inputs and outputs, and a defined escalation path.

## Example use cases

F29 can serve as a reference architecture for:

- corporate innovation portfolios
- R&D opportunity discovery
- technology scouting
- venture-studio pipelines
- internal incubation programs
- AI and automation opportunity assessment
- new-product exploration
- university-industry innovation programs
- research commercialization
- strategic horizon scanning

## Repository structure

```text
.github/workflows/ci.yml
AGENTS/
├── scouting_agent.py
├── opportunity_agent.py
├── experiment_agent.py
├── portfolio_agent.py
└── governance_agent.py
SKILLS/
├── signal_analysis.py
├── opportunity_framing.py
├── experiment_design.py
├── portfolio_reasoning.py
└── governance_design.py
TOOLS/
├── signal_registry.py
├── opportunity_canvas.py
├── experiment_backlog.py
├── portfolio_matrix.py
└── approval_gate.py
benchmarks/cases.json
config/default.yaml
docs/ARCHITECTURE.md
evals/evaluate.py
examples/example.py
memory/store.py
observability/tracing.py
orchestration/orchestrator.py
prompts/system.md
pyproject.toml
run.py
```

## Design principles

1. Treat innovation as evidence-building, not idea generation alone.
2. Separate signals, hypotheses, experiments, and decisions.
3. Keep specialist agent responsibilities narrow and inspectable.
4. Preserve provenance and uncertainty.
5. Use experiments to reduce uncertainty, not to manufacture validation.
6. Manage initiatives as a portfolio rather than isolated projects.
7. Scale governance with consequence.
8. Keep consequential authority with accountable humans.
9. Preserve failed experiments and superseded hypotheses as organizational learning.
10. Evaluate decision quality and governance behavior, not just text quality.

## Responsible use

Use F29 as a multi-agent innovation-management reference implementation and decision-support foundation. Adapt the controls to the organization's industry, risk profile, policies, and regulatory environment. Validate evidence independently and involve qualified technical, financial, legal, privacy, security, regulatory, research, and domain professionals when their expertise is required. Final innovation decisions remain the responsibility of authorized humans.