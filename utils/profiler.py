import time


class Profiler:
    def __init__(self):
        self.start_times = {}
        self.results = {}

    def start(self, stage):
        self.start_times[stage] = time.perf_counter()

    def stop(self, stage):
        if stage not in self.start_times:
            raise ValueError(f"{stage} was never started.")

        elapsed = time.perf_counter() - self.start_times[stage]
        self.results[stage] = elapsed

    def report(self):
        print("\n" + "=" * 80)
        print("PIPELINE PERFORMANCE")
        print("=" * 80)

        total = 0

        for stage, t in self.results.items():
            print(f"{stage:<30}: {t:.4f} sec")
            total += t

        print("-" * 80)
        print(f"{'TOTAL':<30}: {total:.4f} sec")
        print("=" * 80)