"""Real-Time Smart Customer Support & Order Agent.

Python implementation of the class diagram for Lab 3, Task 2 (CSE-301).
Names, attributes, methods, and relationships follow the UML exactly:
    User (abstract) <-- Customer, SupportAgent
    RefundRequest o-- Order        ("References", 0..1 to 1)
    SupportAgentBot o-- Order      ("Queries", 1 to 0..*)
    SupportAgentBot *-- HandoffTicket ("Manages", 1 to 0..*)

UML visibility is kept in Python: + public, # protected (_name), - private (__name).
"""

from abc import ABC, abstractmethod
from datetime import datetime

# shared constants (not part of any class)
RETURN_WINDOW_DAYS = 7
ORDER_STAGES = ["Placed", "Confirmed", "Shipped", "Out for delivery", "Delivered"]
REFUND_STATUSES = ["Requested", "Approved", "Processing", "Refunded", "Cancelled"]
FALLBACK_ANSWER = "I'm not sure about that, so I'll pass this to a person instead of guessing."


def _normalise_text(text):
    """Lower-case a text and turn every non letter/digit into a space ("What's UP?" -> "what s up")."""
    chars = [ch.lower() if ch.isalnum() else " " for ch in text]
    return " ".join("".join(chars).split())


# ------------------------------------------------------------------
# User hierarchy
# ------------------------------------------------------------------
class User(ABC):
    """Abstract base class for everyone who uses the system."""

    def __init__(self, name: str, email: str, phone: str) -> None:
        if not isinstance(name, str) or not name.strip():
            raise ValueError("name must be a non-empty string")
        if not isinstance(email, str) or "@" not in email:
            raise ValueError("email must be a string that contains '@'")
        digits = "".join(ch for ch in str(phone) if ch.isdigit())
        if len(digits) < 10:
            raise ValueError("phone must contain at least 10 digits")

        self._name = name.strip()
        self._email = email.strip().lower()
        self._phone = str(phone).strip()

    @abstractmethod
    def get_role(self) -> str:
        """Return the role name of this kind of user."""

    def get_profile(self) -> str:
        """Return one line that describes the user (uses the role of the subclass)."""
        return f"{self.get_role()}: {self._name} | {self._email} | {self._phone}"


class Customer(User):
    """A shopper who chats with the bot."""

    def __init__(self, name: str, email: str, phone: str, customer_id: str) -> None:
        super().__init__(name, email, phone)
        if not isinstance(customer_id, str) or not customer_id.strip():
            raise ValueError("customer_id must be a non-empty string")
        self.customer_id = customer_id.strip()

    def get_role(self) -> str:
        return "Customer"


class SupportAgent(User):
    """A real person who takes over chats that the bot hands off."""

    def __init__(self, name: str, email: str, phone: str, agent_id: str, is_available: bool = True) -> None:
        super().__init__(name, email, phone)
        if not isinstance(agent_id, str) or not agent_id.strip():
            raise ValueError("agent_id must be a non-empty string")
        self.agent_id = agent_id.strip()
        self.is_available = bool(is_available)

    def get_role(self) -> str:
        return "Support Agent"


# ------------------------------------------------------------------
# Order
# ------------------------------------------------------------------
class Order:
    """One store order. All data is private; it is read only through the methods."""

    def __init__(self, order_id: str, customer_id: str, item_name: str, amount: float,
                 status: str, days_since_delivery: int, expected_date: str) -> None:
        if not isinstance(order_id, str) or not order_id.strip():
            raise ValueError("order_id must be a non-empty string")
        if not isinstance(item_name, str) or not item_name.strip():
            raise ValueError("item_name must be a non-empty string")
        if float(amount) <= 0:
            raise ValueError("amount must be greater than 0")
        if status not in ORDER_STAGES:
            raise ValueError(f"status must be one of {ORDER_STAGES}")
        if status == "Delivered" and days_since_delivery < 0:
            raise ValueError("a delivered order needs days_since_delivery >= 0")
        if status != "Delivered" and days_since_delivery != -1:
            raise ValueError("an order that is not delivered needs days_since_delivery = -1")

        self.__order_id = order_id.strip()
        self.__customer_id = customer_id
        self.__item_name = item_name.strip()
        self.__amount = float(amount)
        self.__status = status
        self.__days_since_delivery = int(days_since_delivery)
        self.__expected_date = expected_date

    def get_order_id(self) -> str:
        return self.__order_id

    def get_status(self) -> str:
        return self.__status

    def is_return_eligible(self) -> bool:
        """True only if the order is delivered and the 7-day return window is still open."""
        return self.__status == "Delivered" and 0 <= self.__days_since_delivery <= RETURN_WINDOW_DAYS

    def get_tracking_info(self) -> dict:
        """Return the details a customer may see about this order."""
        delivered = self.__status == "Delivered"
        return {
            "order_id": self.__order_id,
            "item_name": self.__item_name,
            "amount": self.__amount,
            "status": self.__status,
            "stage": f"{ORDER_STAGES.index(self.__status) + 1} of {len(ORDER_STAGES)}",
            "days_since_delivery": self.__days_since_delivery if delivered else None,
            "expected_date": self.__expected_date,
        }


# ------------------------------------------------------------------
# RefundRequest (aggregation: it references one Order)
# ------------------------------------------------------------------
class RefundRequest:
    """A return/refund request for one order."""

    def __init__(self, return_code: str, order: Order, refund_amount: float, status: str = "Requested") -> None:
        if not isinstance(return_code, str) or not return_code.strip():
            raise ValueError("return_code must be a non-empty string")
        if not isinstance(order, Order):
            raise TypeError("order must be an Order object")
        if float(refund_amount) <= 0:
            raise ValueError("refund_amount must be greater than 0")
        if status not in REFUND_STATUSES:
            raise ValueError(f"status must be one of {REFUND_STATUSES}")

        self.__return_code = return_code.strip()
        self.__order = order
        self.__status = status
        self.__refund_amount = float(refund_amount)

    def cancel_return(self) -> bool:
        """Cancel the return. Allowed only until the refund reaches 'Processing'."""
        if self.__status in ("Requested", "Approved"):
            self.__status = "Cancelled"
            return True
        return False

    def get_refund_status(self) -> dict:
        return {
            "return_code": self.__return_code,
            "order_id": self.__order.get_order_id(),
            "status": self.__status,
            "refund_amount": self.__refund_amount,
        }


# ------------------------------------------------------------------
# HandoffTicket (composition: owned by SupportAgentBot)
# ------------------------------------------------------------------
class HandoffTicket:
    """A chat that the bot passed to a person, with the full conversation attached."""

    def __init__(self, ticket_id: str, order_id: str, reason: str, conversation_log: list, created_at: str) -> None:
        self.ticket_id = ticket_id
        self.order_id = order_id
        self.reason = reason
        self.conversation_log = list(conversation_log)
        self.created_at = created_at

    def get_summary(self) -> dict:
        return {
            "ticket_id": self.ticket_id,
            "order_id": self.order_id,
            "reason": self.reason,
            "messages_shared": len(self.conversation_log),
            "created_at": self.created_at,
        }


# ------------------------------------------------------------------
# SupportAgentBot
# ------------------------------------------------------------------
class SupportAgentBot:
    """The chat agent: answers FAQs, tracks orders, starts refunds, and hands off to a person."""

    def __init__(self, faq_kb: dict, orders_db: dict) -> None:
        self.__faq_kb = dict(faq_kb)        # {faq_id: {"keywords": [...], "answer": "..."}}
        self.__orders_db = dict(orders_db)  # {order_id: Order}  (aggregation: bot queries orders)
        self.__handoff_queue = []           # [HandoffTicket]    (composition: bot owns tickets)

    def answer_faq(self, query: str) -> str:
        """Answer from the FAQ knowledge base only. If nothing matches, do not guess."""
        if not isinstance(query, str) or not query.strip():
            raise ValueError("query must be a non-empty string")
        padded = f" {_normalise_text(query)} "
        best_answer, best_score = FALLBACK_ANSWER, 0
        for entry in self.__faq_kb.values():
            score = 0
            for keyword in entry["keywords"]:
                if f" {_normalise_text(keyword)} " in padded:
                    score += 1
            if score > best_score:
                best_answer, best_score = entry["answer"], score
        return best_answer

    def track_order(self, identifier: str) -> dict:
        """Look up an order by its order number and return its tracking details."""
        if not isinstance(identifier, str) or not identifier.strip():
            return {"found": False, "message": "Please send your order number."}
        order = self.__orders_db.get(identifier.strip())
        if order is None:
            return {"found": False, "message": f"No order found for '{identifier.strip()}'."}
        return {"found": True, **order.get_tracking_info()}

    def request_refund(self, order_id: str) -> dict:
        """Start a refund if the order can be returned; otherwise explain why not."""
        order = self.__orders_db.get(str(order_id).strip())
        if order is None:
            return {"success": False, "reason": "Order not found."}
        if order.get_status() != "Delivered":
            return {"success": False, "reason": "The order has not been delivered yet, so it cannot be returned yet."}
        if not order.is_return_eligible():
            return {
                "success": False,
                "reason": f"The {RETURN_WINDOW_DAYS}-day return window has passed, so a person needs to review this return.",
                "next_step": "escalate_to_human",
            }
        info = order.get_tracking_info()
        refund = RefundRequest(f"RT-{info['order_id']}", order, info["amount"])
        return {"success": True, **refund.get_refund_status()}

    def escalate_to_human(self, order_id: str, reason: str, history: list) -> dict:
        """Create a handoff ticket that carries the whole chat history."""
        if not isinstance(reason, str) or not reason.strip():
            raise ValueError("reason must be a non-empty string")
        if not isinstance(history, list):
            raise TypeError("history must be a list of chat messages")
        ticket = HandoffTicket(
            ticket_id=f"TKT-{len(self.__handoff_queue) + 1:03d}",
            order_id=str(order_id),
            reason=reason.strip(),
            conversation_log=history,
            created_at=datetime.now().strftime("%Y-%m-%d %H:%M:%S"),
        )
        self.__handoff_queue.append(ticket)
        return {**ticket.get_summary(), "queue_position": len(self.__handoff_queue)}
