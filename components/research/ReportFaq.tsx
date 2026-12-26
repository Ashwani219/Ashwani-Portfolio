"use client";

import { useState } from "react";
import { zaggleResearchReport } from "@/data/companyData";

export function ReportFaq() {
  const [query, setQuery] = useState("");
  const terms = query.toLowerCase().match(/[\p{L}\p{N}]+/gu) ?? [];
  const questions = zaggleResearchReport.aiKnowledgeBase.filter(({ question, tag }) => {
    const words = new Set(`${question} ${tag}`.toLowerCase().match(/[\p{L}\p{N}]+/gu));
    return terms.every((term) => words.has(term));
  });

  return (
    <div className="fin-card space-y-4 rounded-xl border border-cyan-500/30 p-6">
      <h3 className="text-base font-bold text-white">Questions answered in the report</h3>
      <p className="text-sm text-slate-300">
        These are fixed answers from the {zaggleResearchReport.researchDate} report, not generated answers or live data.
        See the <a className="text-cyan-300 underline" href="#dcf">DCF</a> and{" "}
        <a className="text-cyan-300 underline" href="#risks">risk analysis</a> sections for more detail.
      </p>
      <label className="block space-y-1 text-sm text-slate-300">
        <span>Filter report questions</span>
        <input
          type="search"
          value={query}
          onChange={(event) => setQuery(event.target.value)}
          placeholder="Try DCF or working capital"
          className="w-full rounded-lg border border-[#1a2336] bg-[#07090e] px-3 py-2 text-white focus-visible:outline-2 focus-visible:outline-cyan-400"
        />
      </label>
      <p className="text-sm text-slate-400" role="status">
        {questions.length ? `${questions.length} matching question(s)` : "No matching question in this report. Try a different keyword."}
      </p>
      <div className="space-y-2">
        {questions.map(({ question, answer }) => (
          <details key={question} className="rounded-lg border border-[#1a2336] bg-[#07090e] p-3">
            <summary className="cursor-pointer text-sm font-semibold text-cyan-200">{question}</summary>
            <p className="mt-2 text-sm leading-relaxed text-slate-300">{answer}</p>
          </details>
        ))}
      </div>
    </div>
  );
}
