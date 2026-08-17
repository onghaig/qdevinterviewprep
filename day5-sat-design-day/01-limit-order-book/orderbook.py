from collections import deque
import heapq
class OrderNode:
    def __init__(self, order_id, side, qty, price):
        self.order_id = order_id
        self.side = side
        self.qty = qty 
        self.price = price
        self.prev = None
        self.next = None
class Level:
    def __init__(self,price):
        self.head = None
        self.tail = None
        self.totalqty = 0
        self.price = price
        self.count =

class LimitOrderBook:
    # hashtable
    # heap to track best bid and best ask
    # each price has a deque of orders

    def __init__(self):
        self.orders = {}
        # order_id : order
        self.prices = {}
        # a dictionary of deques
        self.bestBid = []
        # maxHeap
        self.bestAsk = []
        # minHeap
    def add(self,order_id, side, price, qty):
        newOrder = OrderNode(order_id,side,price,qty)
        self.orders[order_id] = newOrder
        if (price not in self.prices):
            priceQueue = deque()
            self.prices[price] = priceQueue
        self.prices[price] =
        heapq.heappush(self.bestBid, -price) if side == 'buy' else heapq.heappush(self.bestAsk, price)  
    def cancel(self, node):
        if order_id in self.orders:
            order = self.orders[order_id]
            price = order.price
            side = order.side

    def _append(self, order):
        price = order.price
        self.prices[price]

    def best_bid(self):
    
    def best_ask(self):

    def match(self):
