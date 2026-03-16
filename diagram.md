# ByteBites - UML-style Class Diagram

```mermaid
classDiagram
    %% Attributes use UML style: visibility name : type
    class Customer {
        + customerId : String
        + name : String
        + purchaseHistory : List<Transaction>
        + verifyUser() : Boolean
        + getHistory() : List<Transaction>
    }

    class FoodItem {
        + itemId : String
        + name : String
        + price : Float
        + category : String
        + popularityRating : Float
    }

    class Menu {
        + allItems : List<FoodItem>
        + filterByCategory(categoryName : String) : List<FoodItem>
        + getTopRated() : List<FoodItem>
    }

    class Transaction {
        + transactionId : String
        + selectedItems : List<FoodItem>
        + totalCost : Float
        + calculateTotal() : Float
        + processPayment() : Boolean
    }

    %% Relationships with UML multiplicities
    Menu "1" o-- "*" FoodItem : contains
    Transaction "1" o-- "*" FoodItem : selectedItems
    Customer "1" -- "*" Transaction : purchaseHistory
```

Generated as UML-style class diagram: attributes as `visibility name : type`, methods with return types, and multiplicities shown on associations.

**Customer**
`customerId` uniquely identifies a user across orders, `name` supports display and verification, and `purchaseHistory` captures past `Transaction` records for retrieval by `getHistory()` and validation via `verifyUser()`.

**FoodItem**
`itemId` uniquely identifies each menu item, `name` and `category` aid browsing, `price` is needed for totals, and `popularityRating` supports ranked views like top-rated items.

**Menu**
`allItems` is the canonical list to browse, while `filterByCategory()` and `getTopRated()` provide simple, readable access patterns without extra systems.

**Transaction**
`transactionId` uniquely tracks each purchase, `selectedItems` lists what was bought, and `totalCost` is stored after `calculateTotal()` so the `Transaction` encapsulates pricing logic rather than delegating to `Customer`.
