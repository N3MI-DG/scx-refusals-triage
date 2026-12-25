"""One limit on heavy processes shared by every sweep on this machine: SLOTS at a time, none started while memory is short, each capped, so one runaway shape cannot starve the rest."""
import fcntl, os, random, resource, subprocess, time
D = "/tmp/claude-1000/s/713523965336/scratchpad/gaps/slots"; os.makedirs(D, exist_ok=True); SLOTS, FREE_MB, CAP_MB = int(os.environ.get("SLOTS", 8)), 1500, int(os.environ.get("CAP_MB", 2000)); _run = subprocess.run
def avail(): return next(int(l.split()[1]) // 1024 for l in open("/proc/meminfo") if l.startswith("MemAvailable"))
def _lim(): resource.setrlimit(resource.RLIMIT_DATA, (CAP_MB << 20,) * 2); os.nice(10)
def run(*a, **k):
    while True:
        for i in random.sample(range(SLOTS), SLOTS):
            f = open(f"{D}/{i}", "w")
            try: fcntl.flock(f, fcntl.LOCK_EX | fcntl.LOCK_NB)
            except OSError: f.close(); continue
            if avail() < FREE_MB: f.close(); break
            try: return _run(*a, preexec_fn=_lim, **k)   # the wait for a slot is not part of the time limit
            finally: f.close()
        time.sleep(.2 + random.random() * .3)
