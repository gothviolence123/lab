Задание 1
```mermaid
classDiagram
    class SmartLight {
        +int brightness
        +str color
        -bool is_on
        +turn_on() void
        +turn_off() void
        +set_color(new_color: str) void
    }
```
Задание 2
```mermaid
classDiagram
    class CreditCard {
        -str number
        -str cvc
        +str owner_name
        #float balance
        +pay(amount: float) bool
        -check_pin(pin: str) bool
    }
```
Задание 3
```mermaid
classDiagram
    class Character {
        +str name
        +move() void
    }
    class Archer {
        +shoot() void
    }
    class Knight {
        +attack_sword() void
    }

    Character <|-- Archer
    Character <|-- Knight
```
Задание 4
```mermaid
classDiagram
    class Playlist {
        +str name
        +list~Song~ songs
    }
    class Song {
        +str title
        +int duration
    }

    Playlist "1" o-- "*" Song : содержит
```
Задание 5

```mermaid
classDiagram
    class Order {
        +str status
        +list~Product~ items
        +CourierDelivery courier
    }
    class Product {
        +str name
        +float price
    }
    class DeliveryAgent {
        +float speed
    }
    class Courier {
        +call_client() void
    }
    class Drone {
        +fly() void
    }

    Order "1" *-- "1..*" Product : состоит из (композиция)
    DeliveryAgent "1" o-- "*" Order : доставляет (агрегация)
    DeliveryAgent <|-- Courier : наследование
    DeliveryAgent <|-- Drone : наследование
```

Задание 6

```mermaid
classDiagram
    class User {
        +int user_id
        +str username
        +create_post(content: str) Post
        +add_comment(post: Post, text: str) Comment
    }
    class Post {
        +int post_id
        +str content
        +datetime created_at
        +list~Comment~ comments
    }
    class Comment {
        +int comment_id
        +str text
        +User author
    }

    User "1" *-- "*" Post : публикует (композиция)
    Post "1" *-- "*" Comment : содержит (композиция)
    User "1" o-- "*" Comment : пишет (агрегация)
```
