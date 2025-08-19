'''
Welcome to Secure Code Game Season-1/Level-1!

Follow the instructions below to get started:

1. tests.py is passing but code.py is vulnerable
2. Review the code. Can you spot the bug?
3. Fix the code but ensure that tests.py passes
4. Run hack.py and if passing then CONGRATS!
5. If stuck then read the hint
6. Compare your solution with solution.py
'''

from collections import namedtuple
import sys

Order = namedtuple('Order', 'id, items')
Item = namedtuple('Item', 'type, description, amount, quantity')
eps: float = 1e-3

def validorder(order: Order):
    cost: float = 0
    paid: float = 0

    for item in order.items:
        if item.type == 'payment':
            paid += item.amount
        elif item.type == 'product':
            cost += item.amount * item.quantity
        else:
            return "Invalid item type: %s" % item.type

    if paid > 99999:
        return 'Total amount payable for an order exceeded'

    net: float = paid-cost
    if abs(net) > eps:
        return "Order ID: %s - Payment imbalance: $%0.2f" % (order.id, net)
    else:
        return "Order ID: %s - Full payment received!" % order.id