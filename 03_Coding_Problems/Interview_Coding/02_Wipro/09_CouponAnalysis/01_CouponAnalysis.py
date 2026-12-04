import sys


class Cart:
    def __init__(self):
        self.items = {}  # sku -> [quantity, unit_price]
        self.coupon = None

    def add(self, sku, qty, unit_cents):
        if qty < 1 or unit_cents < 1:
            return False

        if sku in self.items:
            self.items[sku][0] += qty
            self.items[sku][1] = unit_cents
        else:
            self.items[sku] = [qty, unit_cents]

        return True

    def remove(self, sku, qty):
        if sku not in self.items or qty < 1:
            return False

        if qty >= self.items[sku][0]:
            del self.items[sku]
        else:
            self.items[sku][0] -= qty

        return True

    def apply_coupon(self, code):
        if code == "SAVE10" or code == "TAKE5":
            self.coupon = code
            return True

        return False

    def total_cents(self):
        subtotal = sum(
            qty * price
            for qty, price in self.items.values()
        )

        if self.coupon == "SAVE10":
            discount = subtotal // 10
        elif self.coupon == "TAKE5":
            discount = 500
        else:
            discount = 0

        return max(0, subtotal - discount)

def main():
    cart = Cart()
    for line in sys.stdin:
        p = line.split()
        if not p:
            continue
        if p[0] == "ADD":
            print("ok" if cart.add(p[1], int(p[2]), int(p[3])) else "no")
        elif p[0] == "REMOVE":
            print("ok" if cart.remove(p[1], int(p[2])) else "no")
        elif p[0] == "COUPON":
            print("ok" if cart.apply_coupon(p[1]) else "no")
        elif p[0] == "TOTAL":
            print(cart.total_cents())


if __name__ == "__main__":
    main()