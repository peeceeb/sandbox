An order-fulfilment service tracks each order through a fixed lifecycle. Allowed transitions: PAY moves CREATED to PAID, SHIP moves PAID to SHIPPED, DELIVER moves SHIPPED to DELIVERED, and CANCEL moves CREATED or PAID to CANCELLED. Events are case-sensitive upper-case words. No other transition is allowed, so DELIVERED and CANCELLED are final. Implement on OrderWorkflow:

1) create_order(order_id): create an order in state CREATED and return True; return False if the id already exists.

2) apply(order_id, event): apply an event and return True if the transition is valid; otherwise (unknown order, unknown event or invalid transition) return False and change nothing.

3) get_state(order_id): the current state, or None for an unknown order.

4) get_history(order_id): the states the order has been in, oldest first, starting with CREATED, or an empty list for an unknown order.

The stdin driver prints 'ok'/'no', the state or 'none', and the history joined with '>'.

How to answer: Edit the existing OrderWorkflow class in the editor and explain your design in chat. Implement create_order(self, order_id), apply(self, order_id, event), get_state(self, order_id), and get_history(self, order_id) while leaving existing signatures and main() unchanged. Walk through your transition table, history storage, and time/space complexity in chat, and run or trace the visible test. Ask me if anything is unclear.