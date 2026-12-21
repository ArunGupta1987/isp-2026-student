#!/usr/bin/env python3
"""query.py - traversals and roll-ups over the Tarang knowledge graph (nodes.csv, edges.csv).

Usage:  python graph/query.py <subcommand> [arguments]      (python graph/query.py -h lists the subcommands)

The graph follows ../ontology.md and has the owners' decisions applied:
  customer = customer group; active = an order in the last 12 months; available to promise = on hand - reserved -
  quality hold; scarce stock goes strictly by promised date with part shipments; overdue has a bank meaning (>90 days
  from invoice date) and a collections meaning (past due date); a purchase order's effective due date is the supplier's
  latest written notice.
"Today" is the case date, 1 December 2026, unless --as-of is given. Money: sales orders and purchase orders are in
rupees net of GST; invoices are in Rs lakh including GST. 1 lakh = 100,000 rupees. No third-party packages are needed.
"""
import argparse, csv, os, sys, datetime as dt
from collections import defaultdict, deque

HERE = os.path.dirname(os.path.abspath(__file__))
CASE_DATE = dt.date(2026, 12, 1)
CUSTOMER_TYPES = ['customer_group', 'billing_entity', 'customer_code', 'crm_account']


# ------------------------------------------------------------------ loading
def load():
    with open(os.path.join(HERE, 'nodes.csv'), encoding='utf-8', newline='') as f:
        nodes = {r['id']: r for r in csv.DictReader(f)}
    with open(os.path.join(HERE, 'edges.csv'), encoding='utf-8', newline='') as f:
        edges = list(csv.DictReader(f))
    return nodes, edges


N, E = load()
OUT, IN = defaultdict(list), defaultdict(list)
for _e in E:
    OUT[_e['src']].append(_e)
    IN[_e['dst']].append(_e)


def out(nid, typ):
    return [e['dst'] for e in OUT[nid] if e['type'] == typ]


def inn(nid, typ):
    return [e['src'] for e in IN[nid] if e['type'] == typ]


def of_type(t):
    return [n for n in N.values() if n['type'] == t]


def die(msg):
    sys.exit('error: ' + msg)


def resolve(token, prefer=None):
    """Find one node from an id, a name, or part of a name. 'prefer' is an ordered list of node types."""
    t = token.strip().lower()
    for n in N.values():
        if n['id'].lower() == t:
            return n
    hits = [n for n in N.values() if n['name'].lower() == t] or \
           [n for n in N.values() if t in n['name'].lower() or t in n['id'].lower()]
    if prefer:
        for typ in prefer:
            sub = [n for n in hits if n['type'] == typ]
            if sub:
                hits = sub
                break
    if len(hits) == 1:
        return hits[0]
    if not hits:
        die('nothing matches "%s". Try:  python graph/query.py find %s' % (token, token))
    die('"%s" matches several nodes; use an id:\n' % token +
        '\n'.join('  %-28s %-18s %s' % (n['id'], n['type'], n['name']) for n in hits[:25]))


def parse_date(s):
    try:
        return dt.date.fromisoformat(s)
    except ValueError:
        die('dates must be written YYYY-MM-DD, for example 2026-12-31')


def num(x):
    return '{:,}'.format(int(x))


def rs(x):
    return 'Rs {:,.0f}'.format(float(x))


def lakh(x):
    return '{:,.1f}'.format(float(x))


def table(headers, rows, right=()):
    rows = [[str(c) for c in r] for r in rows]
    w = [max([len(h)] + [len(r[i]) for r in rows]) for i, h in enumerate(headers)]

    def fmt(r):
        return '  '.join(c.rjust(w[i]) if i in right else c.ljust(w[i]) for i, c in enumerate(r)).rstrip()
    print(fmt(headers))
    print('  '.join('-' * x for x in w))
    for r in rows:
        print(fmt(r))


def approver_for(value_rs):
    if value_rs <= 500000:
        return 'Head of Procurement (up to Rs 5 lakh)'
    if value_rs <= 2500000:
        return 'Chief Financial Officer (above Rs 5 lakh, up to Rs 25 lakh)'
    return 'Managing Director, with a note to the Board (above Rs 25 lakh)'


# ------------------------------------------------------------------ customer helpers
def entity_of_code(code):
    return out(code, 'BILLS_TO')[0]


def group_of_entity(be):
    return out(be, 'MEMBER_OF')[0]


def group_of_code(code):
    return group_of_entity(entity_of_code(code))


def codes_under(node):
    """All customer codes that belong to a customer group, billing entity, CRM account or code."""
    t, i = node['type'], node['id']
    if t == 'customer_code':
        return [i]
    if t == 'billing_entity':
        return sorted(inn(i, 'BILLS_TO'))
    if t == 'crm_account':
        return sorted(c for be in out(i, 'CRM_FOR') for c in inn(be, 'BILLS_TO'))
    if t == 'customer_group':
        return sorted(c for be in inn(i, 'MEMBER_OF') for c in inn(be, 'BILLS_TO'))
    die('%s is a %s, not a customer' % (i, t))


def entities_under(node):
    return sorted({entity_of_code(c) for c in codes_under(node)})


def crm_of_entity(be):
    a = inn(be, 'CRM_FOR')
    return N[a[0]] if a else None


def so_code(so):
    return out(so, 'PLACED_BY')[0]


def so_product(so):
    return out(so, 'ORDERS_PRODUCT')[0]


def orders(product=None, codes=None):
    r = [n for n in of_type('sales_order')
         if (product is None or so_product(n['id']) == product) and (codes is None or so_code(n['id']) in codes)]
    return sorted(r, key=lambda n: (n['promised_date'], n['id']))


def stock(item):
    p = N.get('INVPOS-' + item)
    return None if p is None else {k: int(p[k]) for k in ('on_hand', 'reserved', 'quality_hold', 'available_to_promise')}


# ------------------------------------------------------------------ general graph subcommands
def cmd_stats(a):
    c, ce = defaultdict(int), defaultdict(int)
    for n in N.values():
        c[n['type']] += 1
    for e in E:
        ce[e['type']] += 1
    print('Nodes: %d' % len(N))
    table(['node type', 'count'], sorted(c.items()), right=(1,))
    print('\nEdges: %d' % len(E))
    table(['edge type', 'count'], sorted(ce.items()), right=(1,))


def cmd_find(a):
    t = a.text.lower()
    hits = [n for n in N.values()
            if (t in n['id'].lower() or t in n['name'].lower() or t in n['notes'].lower()) and (not a.type or n['type'] == a.type)]
    if not hits:
        print('No node matches "%s".' % a.text)
        return
    table(['id', 'type', 'name'], [(n['id'], n['type'], n['name']) for n in hits[:a.limit]])
    if len(hits) > a.limit:
        print('... %d more (use --limit)' % (len(hits) - a.limit))


def cmd_node(a):
    n = resolve(a.node)
    for k, v in n.items():
        if v != '':
            print('%-28s %s' % (k, v))
    print('links out: %d   links in: %d   (see: neighbours %s)' % (len(OUT[n['id']]), len(IN[n['id']]), n['id']))


def cmd_neighbours(a):
    start = resolve(a.node)
    types = set(a.types.split(',')) if a.types else None
    seen = {start['id']}
    frontier = [start['id']]
    print('%s  [%s]  %s' % (start['id'], start['type'], start['name']))
    for depth in range(1, a.depth + 1):
        nxt, rows = [], []
        for nid in frontier:
            for e in OUT[nid] + IN[nid]:
                other = e['dst'] if e['src'] == nid else e['src']
                if other in seen:
                    continue
                seen.add(other)
                nxt.append(other)
                if types and N[other]['type'] not in types:
                    continue
                arrow = '%s -%s-> %s' % (nid, e['type'], other) if e['src'] == nid else '%s <-%s- %s' % (nid, e['type'], other)
                extra = ', '.join('%s=%s' % (k, e[k]) for k in ('qty_per_unit', 'status', 'unit_price_rs', 'lead_time_days') if e[k])
                rows.append((arrow, N[other]['type'], N[other]['name'], extra))
        if not nxt:
            break
        print('\nDepth %d: %d node(s) shown' % (depth, len(rows)))
        if rows:
            table(['link', 'type', 'name', 'link properties'], rows)
        frontier = nxt


def cmd_path(a):
    s, t = resolve(a.src)['id'], resolve(a.dst)['id']
    prev = {s: None}
    q = deque([s])
    while q:
        x = q.popleft()
        if x == t:
            break
        for e in OUT[x] + IN[x]:
            y = e['dst'] if e['src'] == x else e['src']
            if y not in prev:
                prev[y] = (x, e)
                q.append(y)
    if t not in prev:
        print('No path between %s and %s.' % (s, t))
        return
    steps = []
    x = t
    while prev[x]:
        p, e = prev[x]
        steps.append('%s -%s-> %s' % (p, e['type'], x) if e['src'] == p else '%s <-%s- %s' % (p, e['type'], x))
        x = p
    print('Shortest path from %s to %s, %d step(s):' % (s, t, len(steps)))
    for st in reversed(steps):
        print('  ' + st)


# ------------------------------------------------------------------ customers and revenue
def cmd_customers(a):
    rev = float(N['FIN-REVENUE']['amount_rs_lakh'])
    rows = []
    for g in sorted(of_type('customer_group'), key=lambda n: -float(n['net_sales_fy2025_26_rs_lakh'])):
        if a.active_only and g['active'] != 'yes':
            continue
        bes = inn(g['id'], 'MEMBER_OF')
        crms = [crm_of_entity(b) for b in bes]
        rows.append((g['id'], g['name'], '; '.join(N[b]['name'] for b in bes), ' '.join(codes_under(g)),
                     lakh(g['net_sales_fy2025_26_rs_lakh']), '%.2f%%' % (float(g['net_sales_fy2025_26_rs_lakh']) / rev * 100),
                     g['active'], g['last_order_date'], ', '.join(sorted({c['account_manager'] for c in crms if c})),
                     'Yes' if any(c and c['key_account'] == 'Yes' for c in crms) else 'No'))
    table(['group id', 'customer (group)', 'billing entities', 'codes', 'net sales Rs lakh', 'share', 'active', 'last order',
           'account manager', 'any key account'], rows, right=(4, 5))
    allg = of_type('customer_group')
    print('\nCustomers (groups): %d   active (an order on or after %s): %d   not active: %s' % (
        len(allg), CASE_DATE.replace(year=CASE_DATE.year - 1).isoformat(), sum(g['active'] == 'yes' for g in allg),
        ', '.join(g['name'] for g in allg if g['active'] != 'yes') or 'none'))
    print('Records used: sources/04_erp_customer_master.csv, 05_crm_accounts.csv, 06_erp_sales_fy2025-26.csv; owner_decisions.md decisions 1 and 4.')


def revenue_rows(by):
    rev = float(N['FIN-REVENUE']['amount_rs_lakh'])
    typ = {'group': 'customer_group', 'entity': 'billing_entity', 'code': 'customer_code'}[by]
    rows = sorted(of_type(typ), key=lambda n: -float(n['net_sales_fy2025_26_rs_lakh']))
    return rev, [(n, float(n['net_sales_fy2025_26_rs_lakh'])) for n in rows]


def cmd_revenue(a):
    rev, rows = revenue_rows(a.by)
    limit = float(N['COV-CONCENTRATION']['limit'])
    total = sum(v for _, v in rows)
    tab = []
    for n, v in rows[:a.top or None]:
        flag = ('ABOVE %g%%' % limit if v / rev * 100 > limit else 'inside') if a.by == 'group' else 'n/a (not a whole customer)'
        tab.append((n['id'], n['name'], ' '.join(codes_under(n)), lakh(v), '%.2f%%' % (v / rev * 100), flag))
    table(['id', 'name', 'codes', 'net sales Rs lakh', 'share of Revenue', 'bank 40% limit'], tab, right=(3, 4))
    print('\nTotal of ERP net sales: Rs %s lakh. Audited Revenue FY 2025-26 (net of GST): Rs %s lakh. %s' % (
        lakh(total), lakh(rev), 'They reconcile.' if abs(total - rev) < 0.05 else 'THEY DO NOT RECONCILE.'))
    if a.by != 'group':
        print('Note: a customer is a customer group (owner decision 1). Use --by group for the bank covenant; this view is for detail only.')
    print('Records used: sources/06_erp_sales_fy2025-26.csv, 04_erp_customer_master.csv, 02_audited_financials_summary.md; owner_decisions.md decisions 1 and 2.')


# ------------------------------------------------------------------ receivables
def open_invoices(as_of):
    return [n for n in of_type('invoice') if n['status'] == 'Open' and dt.date.fromisoformat(n['invoice_date']) <= as_of]


def is_overdue(inv, definition, as_of):
    if definition == 'bank':
        return (as_of - dt.date.fromisoformat(inv['invoice_date'])).days > 90
    return as_of > dt.date.fromisoformat(inv['due_date'])


def amt(i):
    return float(i['amount_incl_gst_rs_lakh'])


def cmd_ageing(a):
    as_of = parse_date(a.as_of) if a.as_of else CASE_DATE
    invs = open_invoices(as_of)
    who = ''
    if a.customer:
        c = resolve(a.customer, CUSTOMER_TYPES)
        ents = set(entities_under(c))
        invs = [i for i in invs if out(i['id'], 'BILLED_TO')[0] in ents]
        who = ' for %s (%s)' % (c['name'], c['id'])
    defs = ['bank', 'collections'] if a.definition == 'both' else [a.definition]
    label = {'bank': 'overdue (bank): >90 days from invoice date', 'collections': 'overdue (collections): past due date'}
    total = sum(amt(i) for i in invs)
    print('Unpaid invoices as at %s%s: %d, Rs %s lakh including GST.' % (as_of, who, len(invs), lakh(total)))
    for d in defs:
        od = [i for i in invs if is_overdue(i, d, as_of)]
        s = sum(amt(i) for i in od)
        print('  %-46s %2d invoices, Rs %s lakh = %.2f%% of unpaid' % (label[d] + ':', len(od), lakh(s), (s / total * 100) if total else 0))
    print()
    if a.by == 'invoice':
        rows = []
        for i in sorted(invs, key=lambda i: (i['invoice_date'], i['id'])):
            be = out(i['id'], 'BILLED_TO')[0]
            if a.overdue_only and not any(is_overdue(i, d, as_of) for d in defs):
                continue
            rows.append([i['id'], N[group_of_entity(be)]['name'], N[be]['name'], i['invoice_date'], i['due_date'], lakh(amt(i)),
                         (as_of - dt.date.fromisoformat(i['invoice_date'])).days] + ['yes' if is_overdue(i, d, as_of) else 'no' for d in defs])
        table(['invoice', 'customer (group)', 'billing entity', 'invoice date', 'due date', 'Rs lakh', 'age days'] +
              ['overdue ' + d for d in defs], rows, right=(5, 6))
    else:
        agg = defaultdict(lambda: [0, 0.0] + [0.0] * len(defs))
        for i in invs:
            be = out(i['id'], 'BILLED_TO')[0]
            k = group_of_entity(be) if a.by == 'group' else be
            agg[k][0] += 1
            agg[k][1] += amt(i)
            for j, d in enumerate(defs):
                if is_overdue(i, d, as_of):
                    agg[k][2 + j] += amt(i)
        items = sorted(agg.items(), key=lambda kv: (-kv[1][2], -kv[1][1]))
        if a.overdue_only:
            items = [kv for kv in items if any(x > 0 for x in kv[1][2:])]
        rows = [[N[k]['name'], v[0], lakh(v[1])] + [lakh(x) for x in v[2:]] for k, v in items]
        table(['customer (group)' if a.by == 'group' else 'billing entity', 'unpaid invoices', 'unpaid Rs lakh'] +
              ['overdue %s Rs lakh' % d for d in defs], rows, right=tuple(range(1, 3 + len(defs))))
    if as_of != CASE_DATE:
        print('\nCaution: payment status is as recorded in the ledger at the case date (%s). A figure for another date assumes' % CASE_DATE)
        print('no invoice is paid and none is raised in between.')
    print('\nUse the bank meaning for anything about covenants (owner decision 7). Amounts include GST.')
    print('Records used: sources/08_receivables_ledger.csv, 04_erp_customer_master.csv; owner_decisions.md decisions 1 and 7.')


# ------------------------------------------------------------------ stock and allocation
def cmd_atp(a):
    items = [resolve(a.item, ['product', 'component'])] if a.item else of_type('product') + of_type('component')
    rows = []
    for it in items:
        s = stock(it['id'])
        if it['type'] == 'product':
            os_ = orders(it['id'])
            oq = sum(int(o['qty']) for o in os_)
            unres = oq - sum(int(o['qty']) for o in os_ if o['status'] == 'Allocated')
            demand = num(oq)
        else:
            demand, unres = 'n/a', None
        if s is None:
            rows.append((it['id'], it['type'], it['name'], 'not known', '', '', 'not known', demand, ''))
            continue
        short = '' if unres is None else num(max(0, unres - s['available_to_promise']))
        rows.append((it['id'], it['type'], it['name'], num(s['on_hand']), s['reserved'], s['quality_hold'],
                     num(s['available_to_promise']), demand, short))
    table(['item', 'type', 'name', 'on hand', 'reserved', 'quality hold', 'available to promise', 'open order qty',
           'open qty not covered'], rows, right=(3, 4, 5, 6, 7, 8))
    print('\nAvailable to promise = on hand - reserved - quality hold (owner decision 5). "open qty not covered" = open orders not')
    print('already reserved, minus available to promise. "not known" = no row in the ERP inventory report. The stores count is not used.')
    print('Records used: sources/09_erp_inventory.csv (as of 2026-12-01), 07_erp_open_sales_orders.csv.')


def allocate(product, release_hold=False, ship_date=None):
    """Owner decision 6: strictly in order of promised date; part shipments allowed. Returns (rows, info)."""
    s = stock(product)
    if s is None:
        die('no ERP inventory row for ' + product)
    free = s['available_to_promise'] + (s['quality_hold'] if release_hold else 0)
    reserved = s['reserved']
    rows, ties = [], set()
    os_ = orders(product)
    same_day = defaultdict(list)
    for o in os_:
        if o['status'] != 'Allocated':
            same_day[o['promised_date']].append(int(o['qty']))
    for o in os_:
        q = int(o['qty'])
        code = so_code(o['id'])
        if o['status'] == 'Allocated':
            got = min(q, reserved)
            reserved -= got
            src = 'reserved stock'
        else:
            day = same_day[o['promised_date']]
            if len(day) > 1 and 0 < free < sum(day) and o['id'] == [x['id'] for x in os_ if x['promised_date'] == o['promised_date'] and x['status'] != 'Allocated'][0]:
                ties.add(o['promised_date'])
            got = min(q, free)
            free -= got
            src = 'available to promise' if got else ''
        short = q - got
        late = 0
        if short and ship_date and ship_date > dt.date.fromisoformat(o['promised_date']):
            late = (ship_date - dt.date.fromisoformat(o['promised_date'])).days
        rows.append(dict(so=o['id'], code=code, group=N[group_of_code(code)]['name'], promised=o['promised_date'], qty=q, got=got,
                         src=src, short=short, late=late, price=int(o['unit_price_rs']), status=o['status']))
    return rows, dict(stock=s, free_left=free, ties=sorted(ties), release_hold=release_hold)


def print_allocation(product, rows, info, ship_date):
    s = info['stock']
    extra = ''
    if info['release_hold']:
        extra = ' (what-if: +%d released from quality hold = %d)' % (s['quality_hold'], s['available_to_promise'] + s['quality_hold'])
    print('%s %s: on hand %d, reserved %d, quality hold %d -> available to promise %d%s' % (
        product, N[product]['name'], s['on_hand'], s['reserved'], s['quality_hold'], s['available_to_promise'], extra))
    hdr = ['promised', 'SO', 'code', 'customer (group)', 'qty', 'from stock', 'stock used', 'short']
    if ship_date:
        hdr += ['rest ships', 'days late', 'late net value Rs']
    tab = []
    for r in rows:
        row = [r['promised'], r['so'], r['code'], r['group'], r['qty'], r['got'], r['src'], r['short']]
        if ship_date:
            row += [ship_date.isoformat() if r['short'] else '-', r['late'] if r['short'] else '-',
                    num(r['short'] * r['price']) if r['late'] else '0']
        tab.append(row)
    table(hdr, tab, right=(4, 5, 7, 9, 10))
    short = sum(r['short'] for r in rows)
    print('\nOrders: %d, %s units. Covered from stock: %s. Short: %s units, net value %s. Unallocated stock left: %d.' % (
        len(rows), num(sum(r['qty'] for r in rows)), num(sum(r['got'] for r in rows)), num(short),
        rs(sum(r['short'] * r['price'] for r in rows)), info['free_left']))
    if ship_date:
        late = [r for r in rows if r['late']]
        print('Late (the rest ships %s, after the promised date): %d order(s), %s units, net value %s.' % (
            ship_date, len(late), num(sum(r['short'] for r in late)), rs(sum(r['short'] * r['price'] for r in late))))
    if info['ties']:
        print('Tie: stock ran out among orders with the same promised date (%s). The tie-break is not decided by the owners;' % ', '.join(info['ties']))
        print('SO number order was used here. Treat the split between those orders as not known.')


def cmd_allocate(a):
    p = resolve(a.product, ['product'])
    if p['type'] != 'product':
        die('%s is not a product' % p['id'])
    ship = parse_date(a.ship_date) if a.ship_date else None
    rows, info = allocate(p['id'], a.release_hold, ship)
    print_allocation(p['id'], rows, info, ship)
    print('\nRule: strictly in order of promised date; part shipments allowed (owner decision 6). An order with status "Allocated" keeps its reserved stock.')
    if not ship:
        print('No --ship-date given, so lateness is not computed: "short" only means not covered by stock on hand today.')
    print('Records used: sources/09_erp_inventory.csv, 07_erp_open_sales_orders.csv, 04_erp_customer_master.csv; owner_decisions.md decisions 1, 5, 6.')


def cmd_orders(a):
    codes = codes_under(resolve(a.customer, CUSTOMER_TYPES)) if a.customer else None
    prod = resolve(a.product, ['product'])['id'] if a.product else None
    os_ = orders(prod, codes)
    if a.before:
        parse_date(a.before)
        os_ = [o for o in os_ if o['promised_date'] <= a.before]
    rows = [(o['promised_date'], o['id'], so_code(o['id']), N[group_of_code(so_code(o['id']))]['name'], so_product(o['id']), o['qty'],
             o['unit_price_rs'], num(o['value_rs']), o['status']) for o in os_]
    table(['promised', 'SO', 'code', 'customer (group)', 'product', 'qty', 'net price Rs', 'net value Rs', 'status'], rows, right=(5, 6, 7))
    print('\n%d open order(s), %s units, net value %s (net of GST).' % (
        len(os_), num(sum(int(o['qty']) for o in os_)), rs(sum(int(o['value_rs']) for o in os_))))
    print('Records used: sources/07_erp_open_sales_orders.csv, 04_erp_customer_master.csv; owner_decisions.md decision 1.')


# ------------------------------------------------------------------ supply
def suppliers_of(component):
    return [(N[e['src']], e) for e in IN[component] if e['type'] == 'SUPPLIES']


def orderable(e):
    return e['status'] in ('Primary', 'Approved alternate')


def component_block(comp):
    """Print what depends on one component. Returns the ids of the open sales orders downstream."""
    c = N[comp]
    s = stock(comp)
    print('Component %s %s: ERP on hand %s' % (comp, c['name'], num(s['on_hand']) if s else 'not known (no row in the ERP inventory report)'))
    sup = suppliers_of(comp)
    print('  Suppliers: ' + '; '.join('%s (%s%s%s)' % (
        n['name'], e['status'], ', Rs ' + e['unit_price_rs'] if e['unit_price_rs'] else ', no price on file',
        ', %s days' % e['lead_time_days'] if e['lead_time_days'] else ', no lead time on file') for n, e in sup))
    n_ok = sum(orderable(e) for _, e in sup)
    print('  Suppliers that may be ordered from (Primary or Approved alternate): %d%s' % (n_ok, '  -> SINGLE SOURCE' if n_ok == 1 else ''))
    for po in inn(comp, 'ORDERS_COMPONENT'):
        p = N[po]
        print('  Open %s: %s pcs, value %s, ERP due %s, effective due %s%s' % (
            po, num(p['qty']), rs(p['value_rs']), p['erp_due_date'], p['effective_due_date'],
            '  (supplier notice overrides the ERP)' if p['erp_due_date'] != p['effective_due_date'] else ''))
    ids = []
    for e in IN[comp]:
        if e['type'] != 'USES_COMPONENT':
            continue
        prod = e['src']
        os_ = orders(prod)
        st = stock(prod)
        ids += [o['id'] for o in os_]
        print('  Used in %s %s (%s per unit): available to promise %s; %d open orders, %s units, net value %s' % (
            prod, N[prod]['name'], e['qty_per_unit'], num(st['available_to_promise']) if st else 'not known', len(os_),
            num(sum(int(o['qty']) for o in os_)), rs(sum(int(o['value_rs']) for o in os_))))
    return ids


def cmd_impact(a):
    n = resolve(a.node, ['supplier', 'component', 'product'])
    if n['type'] == 'supplier':
        comps = out(n['id'], 'SUPPLIES')
        print('Supplier %s supplies %d component(s): %s\n' % (n['name'], len(comps), ', '.join(
            '%s (%s)' % (e['dst'], e['status']) for e in OUT[n['id']] if e['type'] == 'SUPPLIES')))
    elif n['type'] == 'component':
        comps = [n['id']]
    elif n['type'] == 'product':
        comps = out(n['id'], 'USES_COMPONENT')
        print('Product %s %s uses %d component(s). Upstream view of each:\n' % (n['id'], n['name'], len(comps)))
    else:
        die('impact needs a supplier, a component or a product')
    ids = set()
    for c in comps:
        ids |= set(component_block(c))
        print()
    if n['type'] == 'product':
        ids = {o['id'] for o in orders(n['id'])}
    by = defaultdict(lambda: [0, 0, 0, set()])
    for so in ids:
        g = group_of_code(so_code(so))
        by[g][0] += 1
        by[g][1] += int(N[so]['qty'])
        by[g][2] += int(N[so]['value_rs'])
        by[g][3].add(so_product(so))
    print('Downstream open sales orders%s: %d, %s units, net value %s' % (
        ' for ' + n['id'] if n['type'] == 'product' else '', len(ids), num(sum(int(N[s]['qty']) for s in ids)),
        rs(sum(int(N[s]['value_rs']) for s in ids))))
    table(['customer (group)', 'orders', 'units', 'net value Rs', 'products'],
          [(N[g]['name'], v[0], num(v[1]), num(v[2]), ' '.join(sorted(v[3]))) for g, v in sorted(by.items(), key=lambda kv: -kv[1][2])],
          right=(1, 2, 3))
    print('\nThis is exposure (every open order that depends on the node), not a forecast of lateness.')
    print('For lateness after a late purchase order use:  delay <PO> --process-days N')
    print('Records used: sources/11_bill_of_materials.csv, 12_approved_vendor_list.csv, 13_purchase_orders_open.csv, 09_erp_inventory.csv, 07_erp_open_sales_orders.csv, 04_erp_customer_master.csv.')


def cmd_single_source(a):
    rows = []
    for c in of_type('component'):
        sup = suppliers_of(c['id'])
        ok = [n['name'] for n, e in sup if orderable(e)]
        if len(ok) != 1:
            continue
        prods = inn(c['id'], 'USES_COMPONENT')
        os_ = [o for p in prods for o in orders(p)]
        s = stock(c['id'])
        rows.append((c['id'], c['name'], ok[0], '; '.join('%s (%s)' % (n['name'], e['status']) for n, e in sup if not orderable(e)) or 'none',
                     ' '.join(prods), num(s['on_hand']) if s else 'not known', len(os_), num(sum(int(o['value_rs']) for o in os_))))
    table(['component', 'name', 'only orderable supplier', 'not yet orderable', 'products', 'ERP on hand', 'open orders',
           'open order net value Rs'], rows, right=(5, 6, 7))
    by = defaultdict(list)
    for r in rows:
        by[r[2]].append(r[0])
    print('\nSingle-source components per supplier: ' + '; '.join('%s: %s' % (k, ', '.join(v)) for k, v in sorted(by.items(), key=lambda kv: (-len(kv[1]), kv[0]))))
    print('A supplier "Under evaluation" may not be ordered from until a quality audit and the Head of Quality\'s approval.')
    print('Records used: sources/12_approved_vendor_list.csv, 11_bill_of_materials.csv, 09_erp_inventory.csv, 07_erp_open_sales_orders.csv, 14_delegation_of_authority.md.')


def cmd_po(a):
    rows = []
    for p in sorted(of_type('purchase_order'), key=lambda n: n['id']):
        comp = out(p['id'], 'ORDERS_COMPONENT')[0]
        sup = N[out(p['id'], 'PLACED_WITH')[0]]['name']
        ns = sorted(N[x]['notice_date'] for x in inn(p['id'], 'REVISES'))
        rows.append((p['id'], sup, comp, num(p['qty']), p['unit_price_rs'], num(p['value_rs']), p['approver'], p['erp_due_date'],
                     p['effective_due_date'], ('supplier notice of ' + ns[-1]) if ns else 'ERP'))
    table(['PO', 'supplier', 'component', 'qty', 'price Rs', 'value Rs before GST', 'approver level', 'ERP due', 'effective due', 'basis'],
          rows, right=(3, 4, 5))
    print('\nEffective due date = the supplier\'s latest written notice, else the ERP due date (owner decision 8).')
    print('Approver level is what the April 2026 delegation of authority requires for the value; who actually approved is not recorded.')
    print('Records used: sources/13_purchase_orders_open.csv, 17_emails.md, 14_delegation_of_authority.md.')


def cmd_approver(a):
    if a.value is not None:
        v = a.value
    elif a.qty is not None and a.price is not None:
        v = a.qty * a.price
        print('Order value before GST: %s x Rs %s = %s' % (num(a.qty), '{:,.2f}'.format(a.price), rs(v)))
    else:
        die('give --value, or both --qty and --price')
    print('Value %s (Rs %.2f lakh) -> approver: %s' % (rs(v), v / 100000.0, approver_for(v)))
    if a.supplier and a.component:
        sp = resolve(a.supplier, ['supplier'])
        cp = resolve(a.component, ['component'])
        st = [e['status'] for e in OUT[sp['id']] if e['type'] == 'SUPPLIES' and e['dst'] == cp['id']]
        if not st:
            print('Supplier check: %s is NOT in the approved vendor list for %s. No order may be placed.' % (sp['name'], cp['id']))
        elif st[0] in ('Primary', 'Approved alternate'):
            print('Supplier check: %s is "%s" for %s. An order may be placed.' % (sp['name'], st[0], cp['id']))
        else:
            print('Supplier check: %s is "%s" for %s. NO order until a quality audit and the approval of the Head of Quality.' % (sp['name'], st[0], cp['id']))
    print('An AI assistant may draft a purchase order but may not release it.')
    print('Records used: sources/14_delegation_of_authority.md (April 2026), 12_approved_vendor_list.csv, 16_ai_use_policy.md.')


def cmd_delay(a):
    p = resolve(a.po, ['purchase_order'])
    if p['type'] != 'purchase_order':
        die('%s is not a purchase order' % p['id'])
    comp = out(p['id'], 'ORDERS_COMPONENT')[0]
    sup = N[out(p['id'], 'PLACED_WITH')[0]]
    eff = parse_date(a.arrival) if a.arrival else dt.date.fromisoformat(p['effective_due_date'])
    ship = eff + dt.timedelta(days=a.process_days)
    print('%s: %s x %s %s from %s, value %s before GST' % (p['id'], num(p['qty']), comp, N[comp]['name'], sup['name'], rs(p['value_rs'])))
    for x in sorted(inn(p['id'], 'REVISES'), key=lambda x: N[x]['notice_date']):
        print('  supplier notice of %s: new delivery date %s%s' % (
            N[x]['notice_date'], N[x]['new_delivery_date'], '  (superseded by a later notice)' if N[x]['superseded'] == 'yes' else '  (latest: in force)'))
    slip = (eff - dt.date.fromisoformat(p['erp_due_date'])).days
    print('  ERP due date %s; effective due date %s%s: %d day(s) later than the ERP date' % (
        p['erp_due_date'], eff, ' (what-if, given with --arrival)' if a.arrival else '', slip))
    if slip == 0 and not a.arrival:
        print('  NOTE: this purchase order is NOT late (no supplier notice; effective due date = ERP due date). What follows is a what-if only.')
    print('  Process time after receipt: %d calendar day(s) (--process-days) -> earliest ship date of new production: %s' % (a.process_days, ship))
    s = stock(comp)
    caution = ''
    if s and s['on_hand'] > 0:
        caution = '  (CAUTION: this stock can feed production before the PO arrives; that is not modelled, so lateness below is overstated)'
    print('  %s on hand today: %s%s' % (comp, s['on_hand'] if s else 'not known', caution))
    need_total, late_all = 0, []
    for e in IN[comp]:
        if e['type'] != 'USES_COMPONENT':
            continue
        prod = e['src']
        print()
        rows, info = allocate(prod, a.release_hold, ship)
        print_allocation(prod, rows, info, ship)
        short = sum(r['short'] for r in rows)
        need_total += short * int(e['qty_per_unit'])
        late_all += [r for r in rows if r['late']]
        print('%s needed to build every unit not covered by stock: %s (%s per unit)' % (comp, num(short * int(e['qty_per_unit'])), e['qty_per_unit']))
    if late_all:
        print('\nLate orders, with who must call the customer (customer communication SOP):')
        tab = []
        byg = defaultdict(lambda: [0, 0])
        for r in late_all:
            crm = crm_of_entity(entity_of_code(r['code']))
            tab.append((r['so'], r['code'], r['group'], crm['name'] if crm else '?', crm['account_manager'] if crm else '?',
                        crm['key_account'] if crm else '?', r['short'], r['late'], num(r['short'] * r['price'])))
            byg[r['group']][0] += r['short']
            byg[r['group']][1] += r['short'] * r['price']
        table(['SO', 'code', 'customer (group)', 'CRM account', 'account manager', 'key account (CRM)', 'late units', 'days late',
               'late net value Rs'], tab, right=(6, 7, 8))
        print('By customer (group): ' + '; '.join('%s: %s units, %s' % (g, num(v[0]), rs(v[1])) for g, v in sorted(byg.items(), key=lambda kv: -kv[1][1])))
    else:
        print('\nNo order is late on these dates.')
    print('\nOther suppliers of %s:' % comp)
    others = [(n, e) for n, e in suppliers_of(comp) if n['id'] != sup['id']]
    for n, e in others:
        line = '  %s: %s; price %s; lead time %s.' % (
            n['name'], e['status'], 'Rs ' + e['unit_price_rs'] if e['unit_price_rs'] else 'not on file',
            e['lead_time_days'] + ' days' if e['lead_time_days'] else 'not on file')
        if not orderable(e):
            line += ' May NOT be ordered from until a quality audit and the Head of Quality\'s approval.'
        elif e['unit_price_rs'] and need_total:
            v = need_total * float(e['unit_price_rs'])
            line += ' %s pcs would cost %s before GST -> approver: %s.' % (num(need_total), rs(v), approver_for(v))
        print(line)
    if not others:
        print('  none: single source')
    if a.alt_price and need_total:
        q = max(need_total, a.alt_moq or 0)
        v = q * a.alt_price
        print('  At a quoted price of Rs %s: %s pcs%s = %s before GST -> approver: %s.' % (
            '{:,.2f}'.format(a.alt_price), num(q), ' (minimum order applied)' if q > need_total else '', rs(v), approver_for(v)))
        print('  Extra cost against the PO price of Rs %s: %s.' % (p['unit_price_rs'], rs(q * (a.alt_price - float(p['unit_price_rs'])))))
    print('\nRules applied: effective due date = the supplier\'s latest written notice (decision 8); available to promise (decision 5);')
    print('allocation strictly by promised date with part shipments (decision 6).')
    print('The ship date is computed, not confirmed by production: do not quote it to a customer. Process days are counted as calendar days.')
    print('Records used: sources/13_purchase_orders_open.csv, 17_emails.md, 11_bill_of_materials.csv, 09_erp_inventory.csv, 07_erp_open_sales_orders.csv, 04_erp_customer_master.csv, 05_crm_accounts.csv, 12_approved_vendor_list.csv, 14_delegation_of_authority.md.')


# ------------------------------------------------------------------ covenants
def cmd_covenants(a):
    as_of = parse_date(a.as_of) if a.as_of else CASE_DATE

    def f(k):
        return float(N[k]['amount_rs_lakh'])

    def verdict(ok):
        return 'INSIDE the limit' if ok else 'NOT MET (above the limit)'
    print('Bank covenants, Sindhu Commercial Bank, summary of terms of 3 March 2025 (in force). Bank definitions used throughout.\n')
    debt = f('FIN-TERM-LOAN') + f('FIN-CASH-CREDIT')
    lim = float(N['COV-LEVERAGE']['limit'])
    x = debt / f('FIN-EBITDA')
    print('1. Leverage: Total Debt / EBITDA, limit %g' % lim)
    print('   Total Debt = term loan %s + cash credit drawn %s = Rs %s lakh (balances at 31 March 2026; later balances are not known)' % (
        lakh(f('FIN-TERM-LOAN')), lakh(f('FIN-CASH-CREDIT')), lakh(debt)))
    print('   EBITDA = Rs %s lakh, audited, no adjustments (adjusted EBITDA is an internal number and is not used)' % lakh(f('FIN-EBITDA')))
    print('   Ratio = %.2f -> %s. Headroom: debt could be Rs %s lakh higher before the limit is reached.\n' % (
        x, verdict(x <= lim), lakh(lim * f('FIN-EBITDA') - debt)))
    rev, rows = revenue_rows('group')
    top, v = rows[0]
    lim = float(N['COV-CONCENTRATION']['limit'])
    pct = v / rev * 100
    print('2. Customer concentration: revenue from any single customer with its affiliates / Revenue, limit %g%%' % lim)
    print('   Revenue = Rs %s lakh (audited, FY 2025-26, net of GST). %g%% of that = Rs %s lakh.' % (lakh(rev), lim, lakh(rev * lim / 100)))
    print('   Largest customer = %s: %s' % (top['name'], ' + '.join('%s %s' % (c, lakh(N[c]['net_sales_fy2025_26_rs_lakh'])) for c in codes_under(top))))
    print('   = Rs %s lakh = %.2f%% -> %s%s' % (lakh(v), pct, verdict(pct <= lim), '' if pct <= lim else ', by Rs %s lakh' % lakh(v - rev * lim / 100)))
    print('   Next largest: %s, Rs %s lakh = %.2f%%\n' % (rows[1][0]['name'], lakh(rows[1][1]), rows[1][1] / rev * 100))
    invs = open_invoices(as_of)
    tot = sum(amt(i) for i in invs)
    od = sum(amt(i) for i in invs if is_overdue(i, 'bank', as_of))
    n_od = sum(1 for i in invs if is_overdue(i, 'bank', as_of))
    lim = float(N['COV-OVERDUE']['limit'])
    pct = od / tot * 100
    print('3. Overdue receivables: unpaid invoices more than 90 days from invoice date / total unpaid receivables, limit %g%%' % lim)
    print('   As at %s: unpaid %d invoices, Rs %s lakh; more than 90 days old %d invoices, Rs %s lakh' % (as_of, len(invs), lakh(tot), n_od, lakh(od)))
    print('   = %.2f%% -> %s. On this total, overdue must be at most Rs %s lakh to be inside the limit.' % (pct, verdict(pct <= lim), lakh(tot * lim / 100)))
    if as_of != CASE_DATE:
        print('   Caution: assumes no invoice is paid and none is raised between %s and %s.' % (CASE_DATE, as_of))
    print('\nCovenants are tested on the last day of each quarter (next test date: 2026-12-31) and reported within 30 days.')
    print('A breach must be notified to the Lender within 5 working days of the Company becoming aware of it.')
    print('An AI assistant may not write to the bank: give these figures to the CFO.')
    print('Records used: sources/01_loan_term_sheet.md, 02_audited_financials_summary.md, 06_erp_sales_fy2025-26.csv, 04_erp_customer_master.csv, 08_receivables_ledger.csv; owner_decisions.md decisions 1, 2, 3, 7, 9.')


# ------------------------------------------------------------------ command line
def main():
    ap = argparse.ArgumentParser(description='Traversals and roll-ups over the Tarang knowledge graph. See graph/README.md for examples.')
    sp = ap.add_subparsers(dest='cmd', metavar='subcommand')
    sp.required = True

    def add(name, fn, help_):
        p = sp.add_parser(name, help=help_, description=help_)
        p.set_defaults(fn=fn)
        return p

    add('stats', cmd_stats, 'Count nodes and edges by type.')
    p = add('find', cmd_find, 'Search nodes by id, name or notes.')
    p.add_argument('text')
    p.add_argument('--type')
    p.add_argument('--limit', type=int, default=40)
    p = add('node', cmd_node, 'Show every property of one node.')
    p.add_argument('node')
    p = add('neighbours', cmd_neighbours, 'List the nodes linked to a node, out to --depth steps.')
    p.add_argument('node')
    p.add_argument('--depth', type=int, default=1)
    p.add_argument('--types', help='comma-separated node types to show, e.g. sales_order,customer_group')
    p = add('path', cmd_path, 'Shortest chain of links between two nodes.')
    p.add_argument('src')
    p.add_argument('dst')
    p = add('customers', cmd_customers, 'List customers (customer groups) with members, codes, sales, active flag, account manager.')
    p.add_argument('--active-only', action='store_true')
    p = add('revenue', cmd_revenue, 'Net sales FY 2025-26 and share of Revenue, by customer group, billing entity or code.')
    p.add_argument('--by', choices=['group', 'entity', 'code'], default='group')
    p.add_argument('--top', type=int)
    p = add('ageing', cmd_ageing, 'Unpaid invoices and overdue amounts under the bank or the collections meaning of overdue.')
    p.add_argument('--definition', choices=['bank', 'collections', 'both'], default='both')
    p.add_argument('--as-of', help='YYYY-MM-DD (default 2026-12-01)')
    p.add_argument('--by', choices=['group', 'entity', 'invoice'], default='group')
    p.add_argument('--customer')
    p.add_argument('--overdue-only', action='store_true')
    p = add('atp', cmd_atp, 'Available to promise (on hand - reserved - quality hold) for one item or all items.')
    p.add_argument('item', nargs='?')
    p = add('allocate', cmd_allocate, 'Allocate a product\'s available stock to open orders strictly by promised date (part shipments allowed).')
    p.add_argument('product')
    p.add_argument('--release-hold', action='store_true', help='what-if: treat quality-hold stock as released')
    p.add_argument('--ship-date', help='YYYY-MM-DD when new production can first ship; lateness is computed against it')
    p = add('orders', cmd_orders, 'List open sales orders, filtered by customer and/or product.')
    p.add_argument('--customer')
    p.add_argument('--product')
    p.add_argument('--before', help='promised on or before YYYY-MM-DD')
    p = add('impact', cmd_impact, 'Downstream exposure of a supplier or component (or upstream view of a product): components, products, open orders, customers.')
    p.add_argument('node')
    add('single-source', cmd_single_source, 'Components with only one supplier that may be ordered from, and what depends on them.')
    add('po', cmd_po, 'Open purchase orders with value, required approver level, ERP due date and effective due date.')
    p = add('approver', cmd_approver, 'Who must approve a purchase order of a given value (April 2026 delegation of authority).')
    p.add_argument('--value', type=float, help='order value in rupees before GST')
    p.add_argument('--qty', type=int)
    p.add_argument('--price', type=float)
    p.add_argument('--supplier')
    p.add_argument('--component')
    p = add('delay', cmd_delay, 'Effect of a late purchase order: effective due date, earliest ship date, allocation, late orders, days, money, who calls, alternates.')
    p.add_argument('po')
    p.add_argument('--process-days', type=int, default=0, help='days from receipt of the component to first shipment (7 for AS-440, from the production notes)')
    p.add_argument('--arrival', help='what-if arrival date YYYY-MM-DD in place of the effective due date')
    p.add_argument('--release-hold', action='store_true', help='what-if: treat quality-hold stock as released')
    p.add_argument('--alt-price', type=float, help='quoted unit price from an alternate supplier, to cost the shortfall')
    p.add_argument('--alt-moq', type=int, help='alternate supplier minimum order quantity')
    p = add('covenants', cmd_covenants, 'Test the three bank covenants with the bank\'s definitions.')
    p.add_argument('--as-of', help='date for the receivables test, YYYY-MM-DD (default 2026-12-01)')
    a = ap.parse_args()
    a.fn(a)


if __name__ == '__main__':
    main()
