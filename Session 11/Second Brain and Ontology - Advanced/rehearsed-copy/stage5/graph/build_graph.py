#!/usr/bin/env python3
"""Build graph/nodes.csv and graph/edges.csv from the files in sources/.

Run from anywhere:   python graph/build_graph.py
Inputs : ../sources/*.csv, three source documents (audited figures, loan terms, mailbox),
         and two small hand-kept tables in graph/config/ that hold the owners' decisions:
           config/customer_groups.csv   which billing entities form one customer (owner_decisions.md, decision 1)
           config/crm_account_map.csv   which CRM account describes which billing entity (matched by name)
Outputs: nodes.csv, edges.csv (overwritten each run). Node and edge types follow ../ontology.md.
Decisions applied: customer groups (1), active = an order in the last 12 months (4), available to promise =
on hand - reserved - quality hold (5), effective PO due date = the supplier's latest written notice (8).
No third-party packages are needed.
"""
import csv, os, re, sys, datetime as dt

HERE = os.path.dirname(os.path.abspath(__file__))
SRC = os.path.join(HERE, '..', 'sources')
CASE_DATE = dt.date(2026, 12, 1)                    # "today" in the case
ACTIVE_SINCE = dt.date(2025, 12, 1)                 # 12 months before the case date
NODE_COLS = ['id', 'type', 'name', 'erp_name', 'gstin', 'city', 'net_sales_fy2025_26_rs_lakh', 'last_order_date', 'active',
             'status', 'account_manager', 'key_account', 'notes', 'qty', 'unit_price_rs', 'value_rs', 'promised_date',
             'invoice_date', 'amount_incl_gst_rs_lakh', 'terms_days', 'due_date', 'on_hand', 'reserved', 'quality_hold',
             'available_to_promise', 'as_of', 'counted_qty', 'erp_due_date', 'effective_due_date', 'approver',
             'notice_date', 'new_delivery_date', 'superseded', 'amount_rs_lakh', 'limit', 'source']
EDGE_COLS = ['src', 'type', 'dst', 'qty_per_unit', 'status', 'unit_price_rs', 'lead_time_days', 'basis', 'source']
MONTHS = {m: i + 1 for i, m in enumerate('January February March April May June July August September October November December'.split())}


def read(name, folder=SRC):
    with open(os.path.join(folder, name), encoding='utf-8', newline='') as f:
        return list(csv.DictReader(f))


def text(name):
    with open(os.path.join(SRC, name), encoding='utf-8') as f:
        return f.read()


def key(prefix, name):
    """Short stable id from the first word of a name: 'Kiran Castings' -> 'SUP-KIRAN'."""
    return prefix + '-' + re.sub(r'[^A-Z0-9]', '', name.split()[0].upper())


def approver(value_rs):
    """Delegation of authority, April 2026 (order value before GST)."""
    if value_rs <= 500000:
        return 'Head of Procurement'
    if value_rs <= 2500000:
        return 'Chief Financial Officer'
    return 'Managing Director, with a note to the Board'


def main():
    nodes, edges, seen = [], [], set()

    def node(**kw):
        assert kw['id'] not in seen, 'duplicate node id ' + kw['id']
        seen.add(kw['id']); nodes.append(kw)

    def edge(src, typ, dst, **kw):
        edges.append(dict(src=src, type=typ, dst=dst, **kw))

    cm = read('04_erp_customer_master.csv'); crm = read('05_crm_accounts.csv'); sales = read('06_erp_sales_fy2025-26.csv')
    so = read('07_erp_open_sales_orders.csv'); ar = read('08_receivables_ledger.csv'); inv = read('09_erp_inventory.csv')
    cnt = read('10_warehouse_stock_count.csv'); bom = read('11_bill_of_materials.csv'); avl = read('12_approved_vendor_list.csv')
    po = read('13_purchase_orders_open.csv')
    groups = read('customer_groups.csv', os.path.join(HERE, 'config')); crmmap = read('crm_account_map.csv', os.path.join(HERE, 'config'))
    S = lambda n: 'sources/' + n

    # ---- customer side
    srow = {r['cust_code']: r for r in sales}
    entities = []
    for r in cm:
        if r['bill_to_entity'] not in entities:
            entities.append(r['bill_to_entity'])
    ent_id = {e: key('BE', e) for e in entities}
    grp = {g['bill_to_entity']: g for g in groups}
    for g in groups:
        assert g['bill_to_entity'] in ent_id, 'group member not in ERP customer master: ' + g['bill_to_entity']
    ent_codes = {e: [r['cust_code'] for r in cm if r['bill_to_entity'] == e] for e in entities}
    ent_active = {e: any(dt.date.fromisoformat(srow[c]['last_order_date']) >= ACTIVE_SINCE for c in ent_codes[e]) for e in entities}
    ent_sales = {e: sum(float(srow[c]['net_sales_rs_lakh']) for c in ent_codes[e]) for e in entities}
    group_of = {}
    for e in entities:                                   # a billing entity in no named group is a group of one
        if e in grp:
            group_of[e] = (grp[e]['group_id'], grp[e]['group_name'], grp[e]['basis'])
        else:
            group_of[e] = (key('GRP', e), e, 'not in any group named by the owners: a customer on its own')
    done = set()
    for e in entities:
        gid, gname, _ = group_of[e]
        if gid in done:
            continue
        done.add(gid)
        members = [x for x in entities if group_of[x][0] == gid]
        node(id=gid, type='customer_group', name=gname, net_sales_fy2025_26_rs_lakh='%.1f' % sum(ent_sales[x] for x in members),
             last_order_date=max(srow[c]['last_order_date'] for x in members for c in ent_codes[x]),
             active='yes' if any(ent_active[x] for x in members) else 'no',
             notes='%d billing entit%s' % (len(members), 'y' if len(members) == 1 else 'ies'),
             source='owner_decisions.md decision 1; ' + S('06_erp_sales_fy2025-26.csv'))
    for e in entities:
        node(id=ent_id[e], type='billing_entity', name=e, net_sales_fy2025_26_rs_lakh='%.1f' % ent_sales[e],
             active='yes' if ent_active[e] else 'no', source=S('04_erp_customer_master.csv'))
        edge(ent_id[e], 'MEMBER_OF', group_of[e][0], basis=group_of[e][2], source='owner_decisions.md')
    for r in cm:
        s = srow[r['cust_code']]
        node(id=r['cust_code'], type='customer_code', name=r['erp_name'], erp_name=r['erp_name'], gstin=r['gstin'], city=r['city'],
             net_sales_fy2025_26_rs_lakh=s['net_sales_rs_lakh'], last_order_date=s['last_order_date'],
             active='yes' if dt.date.fromisoformat(s['last_order_date']) >= ACTIVE_SINCE else 'no',
             source=S('04_erp_customer_master.csv') + '; ' + S('06_erp_sales_fy2025-26.csv'))
        edge(r['cust_code'], 'BILLS_TO', ent_id[r['bill_to_entity']], source=S('04_erp_customer_master.csv'))
    cmap = {m['account_name']: m for m in crmmap}
    people = []
    for r in crm:
        cid = key('CRM', r['account_name'])
        node(id=cid, type='crm_account', name=r['account_name'], status=r['status'] + ' (CRM status field is not maintained)',
             account_manager=r['account_manager'], key_account=r['key_account'], notes=r['notes'], source=S('05_crm_accounts.csv'))
        m = cmap[r['account_name']]
        edge(cid, 'CRM_FOR', ent_id[m['bill_to_entity']], basis=m['basis'], source=S('05_crm_accounts.csv'))
        pid = 'PER-' + re.sub(r'[^A-Z]', '', r['account_manager'].split()[-1].upper())
        if pid not in people:
            people.append(pid); node(id=pid, type='person', name=r['account_manager'], notes='Sales; account manager', source=S('05_crm_accounts.csv'))
        edge(cid, 'MANAGED_BY', pid, source=S('05_crm_accounts.csv'))

    # ---- products, components, suppliers
    for r in bom:
        if r['product'] not in seen:
            node(id=r['product'], type='product', name=r['product_name'], source=S('11_bill_of_materials.csv'))
        if r['component'] not in seen:
            node(id=r['component'], type='component', name=r['component_name'], source=S('11_bill_of_materials.csv'))
        edge(r['product'], 'USES_COMPONENT', r['component'], qty_per_unit=r['qty_per_unit'], source=S('11_bill_of_materials.csv'))
    sup_id = {}
    for r in avl:
        if r['supplier'] not in sup_id:
            sup_id[r['supplier']] = key('SUP', r['supplier'])
            node(id=sup_id[r['supplier']], type='supplier', name=r['supplier'], source=S('12_approved_vendor_list.csv'))
        edge(sup_id[r['supplier']], 'SUPPLIES', r['component'], status=r['status'], unit_price_rs=r['unit_price_rs'],
             lead_time_days=r['lead_time_days'], source=S('12_approved_vendor_list.csv'))

    # ---- stock
    for r in inv:
        atp = int(r['on_hand']) - int(r['reserved']) - int(r['quality_hold'])
        node(id='INVPOS-' + r['item'], type='inventory_position', name='ERP stock of ' + r['item'], on_hand=r['on_hand'], reserved=r['reserved'],
             quality_hold=r['quality_hold'], available_to_promise=atp, as_of=r['as_of'], source=S('09_erp_inventory.csv'))
        edge('INVPOS-' + r['item'], 'STOCK_OF', r['item'], source=S('09_erp_inventory.csv'))
    for r in cnt:
        node(id='COUNT-' + r['item'], type='stock_count', name='Stores count of ' + r['item'], counted_qty=r['counted_qty'], as_of=r['count_date'],
             notes='monthly check by %s; not the authority for stock' % r['counted_by'], source=S('10_warehouse_stock_count.csv'))
        edge('COUNT-' + r['item'], 'COUNT_OF', r['item'], source=S('10_warehouse_stock_count.csv'))

    # ---- transactions
    for r in so:
        node(id=r['so_no'], type='sales_order', name='%s x %s for %s' % (r['qty'], r['product'], r['cust_code']), qty=r['qty'],
             unit_price_rs=r['unit_price_net_rs'], value_rs=int(r['qty']) * int(r['unit_price_net_rs']), promised_date=r['promised_date'],
             status=r['status'], notes='price and value are net of GST', source=S('07_erp_open_sales_orders.csv'))
        edge(r['so_no'], 'PLACED_BY', r['cust_code'], source=S('07_erp_open_sales_orders.csv'))
        edge(r['so_no'], 'ORDERS_PRODUCT', r['product'], source=S('07_erp_open_sales_orders.csv'))
    for r in ar:
        days = int(re.match(r'(\d+)', r['terms']).group(1))
        due = dt.date.fromisoformat(r['invoice_date']) + dt.timedelta(days=days)
        node(id=r['invoice_no'], type='invoice', name='Invoice to ' + r['bill_to_entity'], invoice_date=r['invoice_date'],
             amount_incl_gst_rs_lakh=r['amount_incl_gst_rs_lakh'], status=r['status'], terms_days=days, due_date=due.isoformat(),
             notes='amount includes GST', source=S('08_receivables_ledger.csv'))
        edge(r['invoice_no'], 'BILLED_TO', ent_id[r['bill_to_entity']], source=S('08_receivables_ledger.csv'))

    # ---- supplier notices of new delivery dates (mailbox), then purchase orders with the effective due date
    notices = {}
    for blk in text('17_emails.md').split('\n---\n'):
        m = re.search(r'\*\*From:\*\* (\S+@\S+)\s+\*\*To:\*\*.*?\*\*Date:\*\* (\S+)\n\*\*Subject:\*\* (.*)\n\n(.*)', blk, re.S)
        if not m:
            continue
        pos = re.findall(r'PO-\d+', m.group(3) + ' ' + m.group(4))
        d = re.search(r'[Rr]evised delivery date[^.]*?(\d{1,2}) (%s) (\d{4})' % '|'.join(MONTHS), m.group(4))
        if pos and d:
            notices.setdefault(pos[0], []).append((m.group(2), dt.date(int(d.group(3)), MONTHS[d.group(2)], int(d.group(1))).isoformat(), m.group(1)))
    for r in po:
        val = int(r['qty']) * int(r['unit_price_rs'])
        ns = sorted(notices.get(r['po_no'], []))
        eff = ns[-1][1] if ns else r['due_date']
        node(id=r['po_no'], type='purchase_order', name='%s x %s from %s' % (r['qty'], r['component'], r['supplier']), qty=r['qty'],
             unit_price_rs=r['unit_price_rs'], value_rs=val, erp_due_date=r['due_date'], effective_due_date=eff, approver=approver(val),
             notes=('effective due date from supplier notice of %s (owner decision 8); ERP not updated' % ns[-1][0]) if ns else 'no supplier notice; ERP due date applies',
             source=S('13_purchase_orders_open.csv') + ('; ' + S('17_emails.md') if ns else ''))
        edge(r['po_no'], 'PLACED_WITH', sup_id[r['supplier']], source=S('13_purchase_orders_open.csv'))
        edge(r['po_no'], 'ORDERS_COMPONENT', r['component'], source=S('13_purchase_orders_open.csv'))
        for i, (nd, new, frm) in enumerate(ns):
            nid = 'NOTICE-%s-%s' % (r['po_no'], nd)
            node(id=nid, type='supplier_notice', name='Notice from %s on %s' % (frm, r['po_no']), notice_date=nd, new_delivery_date=new,
                 superseded='no' if i == len(ns) - 1 else 'yes', source=S('17_emails.md'))
            edge(nid, 'REVISES', r['po_no'], source=S('17_emails.md'))

    # ---- audited figures and covenant limits (parsed from the documents; the build stops if the text is not as expected)
    fin = text('02_audited_financials_summary.md')
    for label, fid in [('Revenue from operations (net of GST)', 'FIN-REVENUE'), ('EBITDA', 'FIN-EBITDA'), ('Profit after tax', 'FIN-PAT'),
                       ('Term loan outstanding', 'FIN-TERM-LOAN'), ('Cash credit drawn', 'FIN-CASH-CREDIT'), ('Trade receivables', 'FIN-TRADE-RECEIVABLES')]:
        m = re.search(r'\| ' + re.escape(label) + r' \| ([\d,\.]+) \|', fin)
        assert m, 'audited figure not found: ' + label
        node(id=fid, type='financial_fact', name=label + ', audited, FY 2025-26', amount_rs_lakh=m.group(1).replace(',', ''), as_of='2026-03-31',
             source=S('02_audited_financials_summary.md'))
    terms = text('01_loan_term_sheet.md')
    for cid, name, pat in [('COV-LEVERAGE', 'Leverage: Total Debt / EBITDA', r'Total Debt divided by EBITDA shall not exceed (\d+(?:\.\d+)?)'),
                           ('COV-CONCENTRATION', 'Customer concentration: largest customer with affiliates / Revenue (%)', r'shall not exceed (\d+)% of Revenue'),
                           ('COV-OVERDUE', 'Overdue receivables: unpaid >90 days from invoice date / total unpaid (%)', r'Overdue Receivables shall not exceed (\d+)% of total unpaid')]:
        m = re.search(pat, terms)
        assert m, 'covenant limit not found: ' + cid
        node(id=cid, type='covenant', name=name, limit=m.group(1), notes='tested on the last day of each quarter; reported within 30 days',
             source=S('01_loan_term_sheet.md'))

    # ---- checks, then write
    for e in edges:
        assert e['src'] in seen and e['dst'] in seen, 'edge to a missing node: %r' % e
    for fname, cols, rows in [('nodes.csv', NODE_COLS, nodes), ('edges.csv', EDGE_COLS, edges)]:
        with open(os.path.join(HERE, fname), 'w', encoding='utf-8', newline='') as f:
            w = csv.DictWriter(f, fieldnames=cols, lineterminator='\n'); w.writeheader(); w.writerows(rows)
    counts = {}
    for n in nodes:
        counts[n['type']] = counts.get(n['type'], 0) + 1
    print('nodes: %d  edges: %d' % (len(nodes), len(edges)))
    for t in sorted(counts):
        print('  %-20s %d' % (t, counts[t]))


if __name__ == '__main__':
    main()
