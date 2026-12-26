const projects = [
  { title: "CDSL Equity Research", category: "EQUITY RESEARCH", summary: "A depository earnings analysis with an NSDL comparison, a downloadable report, and a reproducible valuation model.", href: "https://github.com/Ashwani219/Ashwani-Portfolio/tree/main/research/cdsl" },
  { title: "BTCUSD Risk Case Study", category: "EXECUTION & RISK", summary: "How tight stops, position sizing, fees, and slippage affected a historical simulation.", href: "https://ashwani-backtest-case-study.cloudydotterel9.chatgpt.site" },
  { title: "Equity Research Terminal", category: "RESEARCH WORKSPACE", summary: "A Notion workspace for organizing company research and valuation work.", href: "https://forested-latency-4e9.notion.site/Equity-Research-Terminal-3d2e4d96f0ab819ebd40ef9fb152aefc" },
  { title: "Zaggle Valuation Report", category: "EQUITY RESEARCH", summary: "Independent company analysis with a five-year DCF, peer comparisons, and scenario analysis.", href: "/research/zaggle" },
];

export function SelectedProjects() {
  return (
    <section id="projects" className="mx-auto max-w-7xl scroll-mt-24 px-4 sm:px-6 lg:px-8">
      <h2 className="mb-4 text-2xl font-bold text-white sm:text-3xl">Selected Projects</h2>
      <div className="grid gap-4 sm:grid-cols-2 lg:grid-cols-4">
        {projects.map(({ title, category, summary, href }) => (
          <a key={title} href={href} className="fin-card rounded-xl border border-[#1e293b] p-5 transition-colors hover:border-cyan-500/60 focus-visible:outline-2 focus-visible:outline-cyan-400">
            <p className="text-xs font-mono tracking-wide text-cyan-400">{category}</p>
            <h3 className="mt-2 text-lg font-semibold text-white">{title}</h3>
            <p className="mt-2 text-sm leading-relaxed text-slate-400">{summary}</p>
          </a>
        ))}
      </div>
    </section>
  );
}
