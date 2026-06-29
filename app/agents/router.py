def route_intent(state):
    print("\n" + "="*40)
    print("DEBUG - STATE INSIDE ROUTER:", state)
    print("DEBUG - USER MESSAGE:", state.get("user_message"))
    print("DEBUG - CURRENT STEP:", state.get("current_step"))
    print("="*40 + "\n")

    # Akışın bozulmaması için eski mantığı aynen koruyoruz:
    if state.get("current_step"):
        return "order"

    text = state.get("user_message", "").strip()
    if text == "" or text == "1":
        return "order" if text == "1" else "greeting"
    if text in ["3", "4"]:
        return "rag"
    if text == "5":
        return "handover"
    return "rag"