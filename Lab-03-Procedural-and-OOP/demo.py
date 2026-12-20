"""Demo: loads the LLM-generated datasets, builds the objects, and runs a full support story."""
import json
import os

from support_agent_system import (Customer, HandoffTicket, Order, RefundRequest,
                                  SupportAgent, SupportAgentBot, User)

DATA = os.path.join(os.path.dirname(os.path.abspath(__file__)), "data")


def load_json(name):
    with open(os.path.join(DATA, name), encoding="utf-8") as f:
        return json.load(f)


def load_customers():
    return [Customer(r["name"], r["email"], r["phone"], r["customer_id"]) for r in load_json("customers.json")]


def load_agents():
    return [SupportAgent(r["name"], r["email"], r["phone"], r["agent_id"], r["is_available"])
            for r in load_json("support_agents.json")]


def load_orders():
    return {r["order_id"]: Order(r["order_id"], r["customer_id"], r["item_name"], r["amount"], r["status"],
                                 r["days_since_delivery"], r["expected_date"]) for r in load_json("orders.json")}


def show(title, value):
    print(f"\n--- {title}")
    print(json.dumps(value, indent=2) if isinstance(value, (dict, list)) else value)


if __name__ == "__main__":
    customers, agents, orders = load_customers(), load_agents(), load_orders()
    bot = SupportAgentBot(load_json("faq.json"), orders)
    print(f"Loaded {len(customers)} customers, {len(agents)} agents, {len(orders)} orders.")

    # 1. Inheritance & polymorphism
    for person in (customers[0], agents[0]):
        print(person.get_profile())
    try:
        User("x", "x@x.com", "03001234567")
    except TypeError as err:
        print("Abstract class cannot be created ->", err)

    # 2. FAQ
    for q in ("What is your return policy?", "How long will my refund take?", "Can I pay by cash on delivery?", "Tell me a joke"):
        show(f"answer_faq({q!r})", bot.answer_faq(q))

    # 3. Order tracking
    show("track_order('4521')", bot.track_order("4521"))
    show("track_order('9999')", bot.track_order("9999"))

    # 4. Refunds: eligible, too late, not delivered
    for oid in ("4522", "4523", "4521"):
        show(f"request_refund({oid!r})", bot.request_refund(oid))

    # 5. RefundRequest cancel rule (Requested/Approved can be cancelled, Processing cannot)
    o = orders["4522"]
    early = RefundRequest("RT-4522", o, 19.0)
    late = RefundRequest("RT-4522", o, 19.0, status="Processing")
    print("\n--- cancel_return()")
    print("Requested  ->", early.cancel_return(), early.get_refund_status()["status"])
    print("Processing ->", late.cancel_return(), late.get_refund_status()["status"])

    # 6. Handoff
    history = ["Customer: I want to return order 4523", "Assistant: That order delivered 18 days ago.",
               "Customer: Please let a person check"]
    show("escalate_to_human('4523', ...)", bot.escalate_to_human("4523", "Return outside the 7-day window", history))

    # 7. Encapsulation
    try:
        orders["4522"].__status
    except AttributeError as err:
        print("\nPrivate attribute is hidden ->", err)
