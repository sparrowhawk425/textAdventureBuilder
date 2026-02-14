
 
def cant_pick_it_up():
    lines = [
            "You can't pick that up",
            "No really, you can't pick that up",
            "Are you dense? You can't pick that up",
            "Read my lips. You. Can't. Pick. That. Up.",
            "I give up. :( You've broken my spirit with your stupid attempts to pick that up",
            ":( Maybe if I ignore you, you'll go away",
            "**sigh**"
    ]
    idx = 0
    def wrapper():
        nonlocal lines
        nonlocal idx
        line = lines[idx]
        idx = (idx + 1) % len(lines)
        return line
    return wrapper