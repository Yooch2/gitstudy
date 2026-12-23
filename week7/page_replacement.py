def fifo(pages, frame_size):
    frames, faults = [], 0
    for p in pages:
        if p not in frames:
            faults += 1
            if len(frames) >= frame_size:
                frames.pop(0)          # 가장 먼저 들어온 것을 뺀다
            frames.append(p)
        print(f"{p} -> {frames}")
    return faults

def lru(pages, frame_size):
    frames, faults = [], 0
    for p in pages:
        if p in frames:
            frames.remove(p)           # 참조됐으니 맨 뒤로 보낸다
            frames.append(p)
        else:
            faults += 1
            if len(frames) >= frame_size:
                frames.pop(0)          # 가장 오래 안 쓴 것을 뺀다
            frames.append(p)
        print(f"{p} -> {frames}")
    return faults

ref = [2, 3, 2, 1, 5, 2, 4, 5, 3, 2, 5, 2]

print("[FIFO]"); print("페이지 부재:", fifo(ref, 3))
print("[LRU]");  print("페이지 부재:", lru(ref, 3))
