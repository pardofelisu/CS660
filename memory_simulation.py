from dataclasses import dataclass, field
import threading
import time


@dataclass
class MemoryObject:
    payload: str
    references: set = field(default_factory=set)


class MemoryPool:
    def __init__(self, verbose=True):
        self._objects = {}
        self._roots = {}  # Worker name -> directly held object IDs
        self._next_id = 1
        self._lock = threading.Lock()
        self._verbose = verbose
        self.allocated = 0
        self.reclaimed = 0

    def _log(self, message):
        # Called only while holding the pool lock, keeping log lines ordered.
        if self._verbose:
            print(f'[{threading.current_thread().name}] {message}', flush=True)

    def allocate(self, owner, payload):
        with self._lock:
            object_id = self._next_id
            self._next_id += 1
            self._objects[object_id] = MemoryObject(payload)
            # Allocation and root registration must be one atomic operation.
            self._roots.setdefault(owner, set()).add(object_id)
            self.allocated += 1
            self._log(f'CREATE / ALLOCATE object {object_id}; root owner={owner}')
            return object_id

    def link(self, source, target):
        with self._lock:
            if source not in self._objects or target not in self._objects:
                raise KeyError('Cannot link a reclaimed or unknown object')
            self._objects[source].references.add(target)
            self._log(f'LINK {source} -> {target}')

    def release(self, owner, object_id):
        with self._lock:
            self._roots[owner].remove(object_id)
            if not self._roots[owner]:
                del self._roots[owner]
            self._log(f'RELEASE root {object_id} by {owner}; collection decides liveness')

    def collect(self):
        # Stop-the-world within the simulation: workers cannot mutate the pool
        # during either marking or sweeping. They may still run unrelated code.
        with self._lock:
            self._log('GC BEGIN; exclusive pool access')
            marked = set()
            pending = [oid for roots in self._roots.values() for oid in roots]
            while pending:
                oid = pending.pop()
                if oid in marked:
                    continue  # Also prevents infinite traversal of cycles.
                marked.add(oid)
                pending.extend(self._objects[oid].references)
            self._log(f'MARK reachable={sorted(marked)}')
            garbage = set(self._objects) - marked
            for oid in sorted(garbage):
                del self._objects[oid]
                self.reclaimed += 1
                self._log(f'RECLAIM object {oid}')
            self._log(f'GC END; reclaimed={len(garbage)}, remaining={len(self._objects)}')
            return garbage

    def live_ids(self):
        with self._lock:
            return set(self._objects)

    def summary(self):
        with self._lock:
            return self.allocated, self.reclaimed, len(self._objects)


def worker(pool, number):
    owner = threading.current_thread().name
    try:
        for iteration in range(3):
            parent = pool.allocate(owner, f'worker {number} parent {iteration}')
            child = pool.allocate(owner, f'worker {number} child {iteration}')
            pool.link(parent, child)
            pool.link(child, parent)  # A cycle is reclaimable when unreachable.
            pool.release(owner, child)  # Still reachable through parent.
            time.sleep(0.03 + number * 0.01)  # Simulate work outside the lock.
            pool.release(owner, parent)  # Cycle now has no registered root.
            time.sleep(0.02)
    finally:
        # Each worker also performs cleanup while other workers may be active.
        pool.collect()


def collector(pool, stop):
    while not stop.wait(0.025):
        pool.collect()


def main():
    pool = MemoryPool()
    stop = threading.Event()
    gc_thread = threading.Thread(target=collector, args=(pool, stop), name='Collector')
    workers = [threading.Thread(target=worker, args=(pool, i), name=f'Worker-{i}')
               for i in range(1, 4)]
    gc_thread.start()
    for thread in workers:
        thread.start()
    try:
        for thread in workers:
            thread.join()
    finally:
        stop.set()
        gc_thread.join()
    pool.collect()  # Final sweep after all worker activity has ended.
    allocated, reclaimed, remaining = pool.summary()
    print(f'FINAL allocated={allocated}, reclaimed={reclaimed}, remaining={remaining}')
    assert allocated == reclaimed == 18 and remaining == 0


if __name__ == '__main__':
    main()
