from dataclasses import dataclass, field
from enum import Enum
from typing import Literal, Optional

@dataclass 
class Product:
    id: str
    name: str
    value: float

@dataclass
class AgentClass:
    id: str
    role: Literal["buyer", "seller"]
    reservation_price: float
    persona: str
    concession_rate: float 

@dataclass
class ActionType(str, Enum):
    OFFER = "offer"
    COUNTER = "counter"
    ACCEPT = "accept"
    REJECT = "reject"
    WALK_AWAY = "walk away"

@dataclass
class Action:
    type: ActionType
    price: Optional[float] = None
    reasoning: Optional[str] = None

@dataclass
class NegotationRound:
    product: Product
    buyer: AgentClass
    seller: AgentClass
    max_rnds: int = 10
    history: list[Action] = field(default_factory = list)
    status: Literal["open", "deal", "walked away", "timeout"] = "open"
    final_price: Optional[float] = None
