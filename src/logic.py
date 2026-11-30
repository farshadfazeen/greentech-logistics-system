import sqlite3

ROUTES = [('A',12,25), ('B',8,35), ('C',15,20)]
STAGES = ['Urgent order received for fast track', 'Eco package checked', 'Priority delivery label added', 'Fast track delivery line completed']

def fast_track_process(stage=0):
    if stage == len(STAGES):
        return []
    return [STAGES[stage]] + fast_track_process(stage + 1)

class Logistics:
    def __init__(self, db):
        self.db = db

    def add(self, kind, number, name):
        number, name = number.strip(), name.strip()
        if kind not in ('U','S') or not number or not name:
            raise ValueError('Enter an order number and name.')
        if not number.isascii() or not number.isdigit():
            raise ValueError('Order number must contain digits only.')
        order_id = kind + number
        try:
            self.db.add(order_id, name, kind)
        except sqlite3.IntegrityError:
            raise ValueError('Order ID already exists.') from None
        return order_id

    def pending(self, kind):
        return [r for r in self.db.rows() if r['kind'] == kind and r['status'] == 'Pending']

    def peek(self, kind):
        orders = self.pending(kind)
        if not orders:
            raise ValueError('No pending orders.')
        return orders[-1] if kind == 'U' else orders[0]

    def remove(self, kind):
        order = self.peek(kind)
        self.db.update(order['order_id'], 'Cancelled')
        return order

    def process(self, kind):
        order = self.peek(kind)
        stages = fast_track_process() if kind == 'U' else ['Standard order processed in FIFO order', 'Order ready for dispatch']
        self.db.update(order['order_id'], 'Ready')
        return order, stages

    def search(self, order_id):
        target = order_id.strip().upper()
        for order in self.db.rows():
            if order['order_id'] == target:
                return order
        return None

    def dispatch(self):
        ready = sorted((r for r in self.db.rows() if r['status'] == 'Ready'), key=lambda r:r['ready_at'])
        if not ready:
            raise ValueError('No orders ready for dispatch.')
        order = next((r for r in ready if r['kind'] == 'U'), ready[0])
        route = min(ROUTES, key=lambda r:r[2] if order['kind'] == 'U' else r[1])
        self.db.update(order['order_id'], 'Dispatched', route[0])
        return order, route
