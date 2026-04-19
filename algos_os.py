def get_input():
    frames = int(input("Enter number of frames: "))
    pages = list(map(int, input("Enter page reference string (space separated): ").split()))
    
    print("Frames:", frames)
    print("Page Reference String:", pages)
    
    return frames, pages

def fifo(pages, frames):
    memory = []
    faults = 0

    for page in pages:
        if page not in memory:
            if len(memory) < frames:
                memory.append(page)
            else:
                memory.pop(0)
                memory.append(page)
            faults += 1
        print(memory)

    return faults

def lru(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        if pages[i] not in memory:
            if len(memory) < frames:
                memory.append(pages[i])
            else:
                lru_index = 0
                farthest = i
                for j in range(len(memory)):
                    if memory[j] not in pages[:i]:
                        lru_index = j
                        break
                    else:
                        index = pages[:i][::-1].index(memory[j])
                        if index < farthest:
                            farthest = index
                            lru_index = j
                memory[lru_index] = pages[i]
            faults += 1
        print(memory)

    return faults

def optimal(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        if pages[i] not in memory:
            if len(memory) < frames:
                memory.append(pages[i])
            else:
                future = []
                for m in memory:
                    if m in pages[i+1:]:
                        future.append(pages[i+1:].index(m))
                    else:
                        future.append(float('inf'))
                memory[future.index(max(future))] = pages[i]
            faults += 1
        print(memory)

    return faults

def mru(pages, frames):
    memory = []
    faults = 0

    for i in range(len(pages)):
        if pages[i] not in memory:
            if len(memory) < frames:
                memory.append(pages[i])
            else:
                memory.pop(-1)
                memory.append(pages[i])
            faults += 1
        else:
            memory.remove(pages[i])
            memory.append(pages[i])
        print(memory)

    return faults

def second_chance(pages, frames):
    memory = [-1] * frames
    ref_bit = [0] * frames
    pointer = 0
    faults = 0

    for page in pages:
        if page in memory:
            ref_bit[memory.index(page)] = 1
        else:
            while True:
                if ref_bit[pointer] == 0:
                    memory[pointer] = page
                    pointer = (pointer + 1) % frames
                    break
                else:
                    ref_bit[pointer] = 0
                    pointer = (pointer + 1) % frames
            faults += 1
        print(memory)

    return faults

frames, pages = get_input()

print("\nFIFO Faults:", fifo(pages, frames))
print("LRU Faults:", lru(pages, frames))
print("Optimal Faults:", optimal(pages, frames))
print("MRU Faults:", mru(pages, frames))
print("Second Chance Faults:", second_chance(pages, frames))