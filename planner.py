"""Allocate one activity across ordered, disjoint windows of free time."""

import argparse
from collections import deque


def allocate(minutes, windows, minimum=30, *, splittable=True):
    """Maximize minutes placed, then prefer larger allocations in earlier windows."""
    capacities = tuple(windows)
    if any(type(n) is not int or n < 0 for n in (minutes, minimum, *capacities)) or minimum == 0:
        raise ValueError("Use whole, nonnegative minutes and a positive minimum")
    if not splittable or minutes < minimum:
        blocks = [0] * len(capacities)
        if minutes >= minimum:
            for i, size in enumerate(capacities):
                if size >= minutes:
                    blocks[i] = minutes
                    return tuple(blocks), 0
        return tuple(blocks), minutes

    # gap[r] is the smallest shortfall for a target r using only the suffix.
    # With no windows left, the entire target is unplaced.
    target = min(minutes, sum(size for size in capacities if size >= minimum))
    gap = list(range(target + 1))
    choices = []
    for capacity in reversed(capacities):
        best = gap.copy()  # Skip this window.
        take = [0] * (target + 1)
        candidates = deque()
        for r in range(minimum, target + 1):
            # A block of length r - j leaves j for the suffix. Minimize gap[j]
            # on [r - capacity, r - minimum]. Keep earlier j on equal gaps.
            j = r - minimum
            while candidates and gap[candidates[-1]] > gap[j]:
                candidates.pop()
            candidates.append(j)
            while candidates and candidates[0] < r - capacity:
                candidates.popleft()
            if candidates and gap[candidates[0]] <= best[r]:
                best[r] = gap[candidates[0]]
                take[r] = r - candidates[0]
        gap = best
        choices.append(take)

    remaining = target
    blocks = []
    for step in reversed(choices):
        blocks.append(step[remaining])
        remaining -= blocks[-1]
    return tuple(blocks), minutes - target + remaining


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--target", type=int, help="Minutes of work left")
    parser.add_argument("--windows", nargs="+", type=int, help="Free minutes in time order")
    parser.add_argument("--minimum", type=int, default=30, help="Smallest useful work block")
    parser.add_argument("--single", action="store_true", help="Require a single complete session")
    args = parser.parse_args()
    if args.target is None and args.windows is None and args.minimum == 30 and not args.single:
        print("Free from    Wed  Sat  Sun  Unplaced (minutes)")
        for clock, evening in [("18:30", 120), ("19:30", 60), ("20:00", 30), ("20:15", 15)]:
            (wed, sat, sun), gap = allocate(120, (evening, 60, 30))
            print(f"{clock}       {wed:4} {sat:4} {sun:4} {gap:9}")
        return
    if args.target is None or args.windows is None:
        parser.error("Provide both --target and --windows")
    try:
        blocks, gap = allocate(args.target, args.windows, args.minimum, splittable=not args.single)
    except ValueError as exc:
        parser.error(str(exc))
    print(f"Plan {list(blocks)} | placed {sum(blocks)} min | unplaced {gap} min")


if __name__ == "__main__":
    main()
