const foundations = [
  ["Deterministic by design", "Future determinations will come from released, versioned Engine data—not from this interface or an AI model."],
  ["Evidence remains visible", "Decision surfaces will expose provenance, effective dates, limitations, and replay linkage."],
  ["Authority stays separated", "Proviso prepares and explains records; external institutions retain their legal authority."],
] as const;

export function App() {
  return (
    <div className="min-h-screen bg-canvas text-ink">
      <header className="border-b border-line bg-surface/90">
        <div className="mx-auto flex max-w-6xl items-center justify-between px-5 py-5 sm:px-8">
          <a className="rounded-sm text-xl font-semibold tracking-tight focus:outline-none focus:ring-2 focus:ring-focus" href="#main">Proviso</a>
          <span className="rounded-full border border-line bg-muted px-3 py-1 text-xs font-semibold uppercase tracking-widest text-subtle">Foundation skeleton</span>
        </div>
      </header>
      <main id="main">
        <section className="mx-auto grid max-w-6xl gap-12 px-5 py-20 sm:px-8 lg:grid-cols-[1.3fr_0.7fr] lg:py-28">
          <div>
            <p className="mb-5 text-sm font-semibold uppercase tracking-[0.2em] text-accent">Proviso Engine foundation</p>
            <h1 className="max-w-3xl text-4xl font-semibold leading-tight tracking-tight sm:text-6xl">Trade assurance, grounded in evidence</h1>
            <p className="mt-7 max-w-2xl text-lg leading-8 text-subtle">This repository currently provides the application skeleton and operational health contract. Trade assessment, corpus, identity, and institutional workflows are not enabled yet.</p>
          </div>
          <aside className="rounded-3xl border border-line bg-surface p-7 shadow-panel" aria-labelledby="boundary-heading">
            <h2 id="boundary-heading" className="text-lg font-semibold">Current boundary</h2>
            <dl className="mt-6 space-y-5 text-sm">
              <div><dt className="font-semibold text-subtle">Available</dt><dd className="mt-1">Application shell and API health</dd></div>
              <div><dt className="font-semibold text-subtle">Not yet available</dt><dd className="mt-1">Trade determinations and record workflows</dd></div>
              <div><dt className="font-semibold text-subtle">Coverage</dt><dd className="mt-1">No runtime coverage claim</dd></div>
            </dl>
          </aside>
        </section>
        <section className="border-y border-line bg-surface" aria-labelledby="principles-heading">
          <div className="mx-auto max-w-6xl px-5 py-16 sm:px-8">
            <h2 id="principles-heading" className="text-2xl font-semibold tracking-tight">Foundation commitments</h2>
            <div className="mt-8 grid gap-5 md:grid-cols-3">
              {foundations.map(([title, copy]) => (
                <article key={title} className="rounded-2xl border border-line bg-canvas p-6">
                  <h3 className="font-semibold">{title}</h3><p className="mt-3 text-sm leading-6 text-subtle">{copy}</p>
                </article>
              ))}
            </div>
          </div>
        </section>
      </main>
      <footer className="mx-auto max-w-6xl px-5 py-8 text-sm text-subtle sm:px-8">Proviso 0.1.0 repository foundation</footer>
    </div>
  );
}
