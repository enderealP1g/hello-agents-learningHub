"""Run with Python and hello-agents 0.2.9. No model API is required."""

import json

from hello_agents.context import ContextBuilder, ContextConfig, ContextPacket
from hello_agents.context.builder import count_tokens


def build_and_assess(builder, query, packets, required_facts):
    context = builder.build(
        user_query=query,
        system_instructions="You are reviewing a CSV importer.",
        additional_packets=packets,
    )

    supporting_lines = []
    section = ""
    for line in context.splitlines():
        if line.strip() in {"[Role & Policies]", "[Task]", "[State]", "[Evidence]", "[Context]", "[Output]"}:
            section = line.strip()
        elif section in {"[State]", "[Evidence]"} and line.strip():
            if line.strip() not in {"关键进展与未决问题：", "事实与引用："}:
                supporting_lines.append(line.strip())

    facts = {
        fact: any(fact.casefold() in line.casefold() for line in supporting_lines)
        for fact in dict.fromkeys(required_facts)
    }
    relevant_lines = [
        line for line in supporting_lines
        if any(fact.casefold() in line.casefold() for fact in facts)
    ]
    missing_facts = [fact for fact, found in facts.items() if not found]
    required_sections = ("[Role & Policies]", "[Task]", "[Output]")
    sections_present = set(context.splitlines())
    missing_sections = [name for name in required_sections if name not in sections_present]
    total_tokens = count_tokens(context)
    useful_tokens = count_tokens("\n".join(dict.fromkeys(relevant_lines)))
    budget = builder.config.get_available_tokens()

    suggestions = []
    if len(relevant_lines) < len(supporting_lines) or len(set(supporting_lines)) < len(supporting_lines):
        suggestions.append("去重并移除与本题无关的证据行。")
    if missing_facts:
        suggestions.append("重新检索缺失事实，优先保留原始证据。")
    if missing_sections or total_tokens > budget:
        suggestions.append("给任务和输出约束预留预算，再压缩历史和附加证据。")

    return context, {
        "tokens": total_tokens,
        "budget": budget,
        "density": round(useful_tokens / max(total_tokens, 1), 3),
        "relevance": round(len(relevant_lines) / max(len(supporting_lines), 1), 3),
        "completeness": round(
            1 - (len(missing_facts) + len(missing_sections)) / (len(facts) + len(required_sections)),
            3,
        ),
        "missing_facts": missing_facts,
        "missing_sections": missing_sections,
        "suggestions": suggestions,
    }


def main():
    builder = ContextBuilder(config=ContextConfig(max_tokens=600, min_relevance=0.0))
    query = "Which safeguards does the CSV importer enforce?"
    facts = ("rejects an empty ID", "limits a batch to 500 rows")
    evidence = [ContextPacket(content=fact, metadata={"type": "retrieval"}) for fact in facts]
    unrelated = ContextPacket(content="The landing page uses a new font.", metadata={"type": "retrieval"})

    _, baseline = build_and_assess(builder, query, evidence, facts)
    _, degraded = build_and_assess(builder, query, [evidence[0], unrelated], facts)
    assert baseline["completeness"] == 1.0
    assert degraded["missing_facts"] == [facts[1]]
    assert degraded["relevance"] < baseline["relevance"]
    assert degraded["density"] < baseline["density"]
    print(json.dumps({"baseline": baseline, "degraded": degraded}, ensure_ascii=False, indent=2))


if __name__ == "__main__":
    main()
