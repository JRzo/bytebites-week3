# Customer: represents a user, storing their name and purchase history for verification.
# FoodItem: represents an item for sale, storing name, price, category, and popularity rating.
# Menu: represents the full collection of FoodItems and supports category-based filtering.
# Transaction: represents a grouped purchase, storing selected items and computing total cost.

class Customer:
    def __init__(self, customerId, name):
        self.customerId = customerId
        self.name = name
        self.purchaseHistory = []  # List to store Transaction objects

    def verifyUser(self):
        pass

    def getHistory(self):
        return self.purchaseHistory


class FoodItem:
    def __init__(self, itemId, name, price, category, popularityRating):
        self.itemId = itemId
        self.name = name
        self.price = price
        self.category = category
        self.popularityRating = popularityRating


class Menu:
    def __init__(self):
        self.allItems = []  # List of FoodItem objects

    def filterByCategory(self, categoryName):
        """Return items whose category matches categoryName."""
        return [item for item in self.allItems if item.category == categoryName]

    def getTopRated(self):
        """Return items sorted by popularityRating, highest first."""
        return sorted(self.allItems, key=lambda item: item.popularityRating, reverse=True)


class Transaction:
    def __init__(self, transactionId):
        self.transactionId = transactionId
        self.selectedItems = []
        self.totalCost = 0.0

    def calculateTotal(self):
        """Sum item prices and update totalCost."""
        self.totalCost = sum(item.price for item in self.selectedItems)
        return self.totalCost

    def processPayment(self):
        pass
