def bihogo_boys(herds):
    # Step 1: Calculate the XOR of all herds to determine the current game state
    xor = 0
    for h in herds:
        xor ^= h  # XOR accumulates the parity of all herd sizes

    # Step 2: Define a helper function to check if a state is safe
    def safe(h):
        # Unsafe if exactly two herds have 1 and the rest are 0 — a known losing trap
        return not (h.count(1) == 2 and h.count(0) == len(h) - 2)

    # Step 3: Try the optimal XOR move — reduce a herd to make XOR zero
    for i, h in enumerate(herds):
        t = h ^ xor  # Target value that would zero out the XOR
        if t < h:  # Only valid if it reduces the herd
            temp = herds.copy(); temp[i] = t  # Simulate the move
            if safe(temp):  # Only apply if it doesn't leave a trap
                herds[i] = t
                return herds

    # Step 4: Try reducing any herd > 1 to 0 or 1, if it leads to a safe state
    for i, h in enumerate(herds):
        for new in [0, 1]:  # Try both reductions
            if h > 1:
                temp = herds.copy(); temp[i] = new  # Simulate the move
                if safe(temp):  # Apply only if safe
                    herds[i] = new
                    return herds

    # Step 5: Try removing a herd of size 1, if it avoids the trap
    for i, h in enumerate(herds):
        if h == 1:
            temp = herds.copy(); temp[i] = 0  # Simulate removal
            if safe(temp):  # Apply only if safe
                herds[i] = 0
                return herds

    # Step 6: Fallback — reduce any herd > 1 by 1, if no better move exists
    for i, h in enumerate(herds):
        if h > 1:
            herds[i] -= 1  # Make a minimal reduction
            return herds

    # Step 7: No move made — return unchanged (should rarely happen)
    return herds

# Example usage
print(bihogo_boys([1, 0, 5]))  # Bot will make a safe move to avoid traps

#use of enumerate
# The use of enumerate allows us to loop through both the index (i) and the value (h) of each herd.
# This is essential because we need the index to modify specific elements in the list (herds[i]),
# while using the value to apply game logic like XOR and safety checks.