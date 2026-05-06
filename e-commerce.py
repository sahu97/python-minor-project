class Product:
    def __init__(self, name, price):
        self.name = name
        self.price = price

    def __str__(self):
        return f"{self.name}: ${self.price:.2f}"


class ShoppingCart:
    def __init__(self):
        self.products = []

    def add_product(self, product):
        self.products.append(product)

    def remove_product(self, product):
        if product in self.products:
            self.products.remove(product)

    def get_total(self):
        return sum(product.price for product in self.products)

    def __str__(self):
        items = "\n".join(str(p) for p in self.products)
        return f"Shopping Cart:\n{items}\nTotal: ${self.get_total():.2f}"


class Coupon:
    def __init__(self, code, discount_type, value):
        self.code = code
        self.discount_type = discount_type 
        self.value = value

    def __str__(self):
        if self.discount_type == 'percentage':
            return f"Coupon {self.code}: {self.value}% off"
        elif self.discount_type == 'fixed':
            return f"Coupon {self.code}: ${self.value} off"


def apply_discount(total, coupon):
    if coupon.discount_type == 'percentage':
        return total * (1 - coupon.value / 100)
    elif coupon.discount_type == 'fixed':
        return max(0, total - coupon.value)
    return total


class Order:
    def __init__(self, cart, customer_name):
        self.cart = cart
        self.customer_name = customer_name
        self.total = cart.get_total()
        self.payment_processor = None

    def apply_coupon(self, coupon):
        self.total = apply_discount(self.total, coupon)

    def set_payment_method(self, payment_processor):
        self.payment_processor = payment_processor

    def checkout(self):
        if self.payment_processor:
            self.payment_processor.process_payment(self.total)
            print(f"Order for {self.customer_name} completed. Total paid: ${self.total:.2f}")
        else:
            print("No payment method set.")

    def __str__(self):
        return f"Order for {self.customer_name}\n{self.cart}\nDiscounted Total: ${self.total:.2f}"


class PaymentProcessor:
    def process_payment(self, amount):
        raise NotImplementedError("Subclasses must implement process_payment")


class CreditCard(PaymentProcessor):
    def __init__(self, card_number, expiry_date, cvv):
        self.card_number = card_number
        self.expiry_date = expiry_date
        self.cvv = cvv

    def process_payment(self, amount):
       
        print(f"Processing credit card payment of ${amount:.2f} with card ending in {self.card_number[-4:]}")
      
        return True


class PayPal(PaymentProcessor):
    def __init__(self, email):
        self.email = email

    def process_payment(self, amount):
       
        print(f"Processing PayPal payment of ${amount:.2f} for {self.email}")

        return True


class Crypto(PaymentProcessor):
    def __init__(self, wallet_address):
        self.wallet_address = wallet_address

    def process_payment(self, amount):
      
        print(f"Processing crypto payment of ${amount:.2f} to wallet {self.wallet_address[:10]}...")
      
        return True



if __name__ == "__main__":
   
    laptop = Product("Laptop", 999.99)
    mouse = Product("Mouse", 25.99)
    keyboard = Product("Keyboard", 75.50)

    
    cart = ShoppingCart()
    cart.add_product(laptop)
    cart.add_product(mouse)
    cart.add_product(keyboard)

    print("Original Cart:")
    print(cart)
    print()

    order = Order(cart, "John Doe")

    
    discount_coupon = Coupon("SAVE10", "percentage", 10)
    order.apply_coupon(discount_coupon)

    print("Order with discount:")
    print(order)
    print()

    # Set payment method
    payment = CreditCard("1234567890123456", "12/25", "123")
    order.set_payment_method(payment)

    # Checkout
    order.checkout()