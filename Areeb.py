room, inv, open_door = "cell", [], False
print("Commands: north, south, east, take key, take torch, use key, quit")
while True:
    if room == "cell":
        print("Cell. Door NORTH.", "Key here." if "key" not in inv else "")
    elif room == "hall":
        print("Hall. SOUTH=cell, EAST=stairs.", "Torch here." if "torch" not in inv else "")
    elif room == "stairs":
        if "torch" in inv: print("You lit the stairs and escaped! Win!"); break
        print("Too dark! Back to hall."); room = "hall"; continue
    c = input("> ").strip().lower()
    if c == "quit": break
    elif c == "take key" and room == "cell": inv.append("key"); print("Got key.")
    elif c == "take torch" and room == "hall": inv.append("torch"); print("Got torch.")
    elif c == "use key" and room == "cell" and "key" in inv: open_door = True; print("Unlocked.")
    elif c == "north" and room == "cell": room = "hall" if open_door else print("Locked.") or "cell"
    elif c == "south" and room == "hall": room = "cell"
    elif c == "east" and room == "hall": room = "stairs"
    else: print("?")
      
