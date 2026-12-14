#!/usr/bin/env python3

class CashRegister:
  def __init__(self, discount=0):
    self._discount = 0
    self.items = []
    self.previous_transactions = []
    self._transaction_amounts = []
    self._total = 0
    self.discount = discount

  @property
  def total(self):
    return self._total

  @total.setter
  def total(self, value):
    self._total = value
    if value == 0:
      self._transaction_amounts = [0] * len(self.previous_transactions)

  @property
  def discount(self):
    return self._discount

  @discount.setter
  def discount(self, value):
    if isinstance(value, int) and not isinstance(value, bool) and 0 <= value <= 100:
      self._discount = value
    else:
      print("Not valid discount")

  def add_item(self, item, price, quantity=1):
    transaction = {"item": item, "price": price, "quantity": quantity}
    amount = price * quantity
    self.previous_transactions.append(transaction)
    self._transaction_amounts.append(amount)
    self.items.extend([item] * quantity)
    self.total += amount

  def apply_discount(self):
    if not self.previous_transactions or self.discount == 0:
      print("There is no discount to apply.")
      return

    discount_factor = (100 - self.discount) / 100
    self.total *= discount_factor
    self._transaction_amounts = [
      amount * discount_factor for amount in self._transaction_amounts
    ]
    print(f"After the discount, the total comes to ${self.total:g}.")

  def void_last_transaction(self):
    if not self.previous_transactions:
      print("There is no transaction to void.")
      return

    transaction = self.previous_transactions.pop()
    amount = self._transaction_amounts.pop()
    for _ in range(transaction["quantity"]):
      self.items.remove(transaction["item"])
    self.total -= amount
