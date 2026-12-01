import { Fragment, useMemo, useState } from 'react';

const dash = <span className="none">—</span>;
const yes = (b) => (b ? 'Yes' : dash);

export default function UnitLookup({ units, buildings }) {
  const [query, setQuery] = useState('');
  const [at, setAt] = useState('all');
  const [sort, setSort] = useState({ field: 'order', dir: 'asc' });
  const [open, setOpen] = useState(() => new Set());

  const rows = useMemo(() => {
    const q = query.trim().toLowerCase();
    const out = units
      .map((u, i) => ({ ...u, order: i }))
      .filter((u) => (at === 'all' || u.at === at) && (!q || u.name.toLowerCase().includes(q)));
    const dir = sort.dir === 'asc' ? 1 : -1;
    return out.sort((a, b) => {
      if (sort.field === 'gold' || sort.field === 'hp') {
        // Units with no published number sort last in either direction.
        const av = a[sort.field], bv = b[sort.field];
        if (av == null || bv == null) return (av == null) - (bv == null) || a.order - b.order;
        return (av - bv) * dir || a.order - b.order;
      }
      if (sort.field === 'name') return a.name.localeCompare(b.name) * dir;
      return (a.order - b.order) * dir;
    });
  }, [units, query, at, sort]);

  const toggle = (name) =>
    setOpen((s) => {
      const n = new Set(s);
      n.has(name) ? n.delete(name) : n.add(name);
      return n;
    });

  const SortHead = ({ label, field, align }) => {
    const on = sort.field === field;
    return (
      <th className={align === 'right' ? 'num' : undefined}>
        <button
          type="button"
          className={`sortbtn${on ? ' on' : ''}`}
          onClick={() => setSort({ field, dir: on && sort.dir === 'asc' ? 'desc' : 'asc' })}
        >
          {label}
          <span className="caret">{on ? (sort.dir === 'asc' ? '▲' : '▼') : ''}</span>
        </button>
      </th>
    );
  };

  return (
    <div className="shc">
      <div className="flw-bar">
        <input
          type="search"
          className="alc-search flw-q"
          placeholder="Search unit…"
          value={query}
          onChange={(e) => setQuery(e.target.value)}
          aria-label="Search units"
        />
        <select
          className="alc-dlc"
          value={at}
          onChange={(e) => setAt(e.target.value)}
          aria-label="Filter by where the unit is trained"
        >
          <option value="all">Every building</option>
          {buildings.map((b) => (
            <option key={b} value={b}>{b}</option>
          ))}
        </select>
      </div>

      <p className="flw-count">{rows.length} of {units.length}</p>

      <div className="alc-scroll">
        <table className="alc-table shc-table">
          <thead>
            <tr>
              <SortHead label="Unit" field="name" />
              <SortHead label="Gold" field="gold" align="right" />
              <SortHead label="HP" field="hp" align="right" />
              <th className="num" title="Archer hits to kill">Arrows<br />to kill</th>
              <th className="num" title="Crossbowman hits to kill">Bolts<br />to kill</th>
              <th>Melee</th>
              <th>Ranged</th>
              <th>Defense</th>
              <th>Speed</th>
              <th>Ladders</th>
              <th>Moat</th>
              <th>Notes</th>
            </tr>
          </thead>
          <tbody>
            {rows.map((u) => {
              const flagged = u.conflicts.length > 0;
              const isOpen = open.has(u.name);
              return (
                <Fragment key={u.name}>
                  <tr>
                    <th scope="row">
                      <span className="shc-name">
                        {u.links[0] ? (
                          <a href={u.links[0].url} target="_blank" rel="noopener noreferrer">{u.name}</a>
                        ) : (
                          u.name
                        )}
                        {flagged && (
                          <button
                            type="button"
                            className={`shc-flag${isOpen ? ' on' : ''}`}
                            aria-expanded={isOpen}
                            onClick={() => toggle(u.name)}
                            title="Sources disagree; tap to see how"
                          >
                            ⚑
                          </button>
                        )}
                      </span>
                      <span className="shc-sub">{u.at}</span>
                      {u.equipment && (
                        <span className="shc-sub">
                          {/* Wrap only between items, so "leather armor" stays on one line. */}
                          {u.equipment.split(', ').map((e, i, all) => (
                            <span key={e} className="nowrap">{e}{i < all.length - 1 ? ', ' : ''}</span>
                          ))}
                        </span>
                      )}
                    </th>
                    <td className="num">{u.gold}</td>
                    <td className="num">{u.hp != null ? u.hp.toLocaleString('en-US') : dash}</td>
                    <td className="num">{u.arrows ?? dash}</td>
                    <td className="num">{u.bolts ?? dash}</td>
                    <td>{u.melee ?? dash}</td>
                    <td>{u.ranged ?? dash}</td>
                    <td>{u.defense ?? dash}</td>
                    <td className="nowrap">{u.speed ?? dash}</td>
                    <td>{yes(u.ladders)}</td>
                    <td>{yes(u.moat)}</td>
                    <td className="shc-note">{u.note ?? dash}</td>
                  </tr>
                  {isOpen && (
                    <tr className="shc-noterow">
                      <td colSpan={12}>
                        {u.conflicts.map((c) => <p key={c} className="shc-conflict">⚑ {c}</p>)}
                      </td>
                    </tr>
                  )}
                </Fragment>
              );
            })}
          </tbody>
        </table>
      </div>

      {rows.length === 0 && <p className="alc-hint">No unit matches that search.</p>}
    </div>
  );
}
