from time import perf_counter
import requests

def run_day(part1, part2, day):
    data =  get_input(day, 2025, "53616c7465645f5f9f079ce979b5855bf8bdbcf77c5ac0ebe0c1b21174f074b107cf4477e853efc2af73dd1e7edd96874e8f382dc0a40cd058cfacb540c5fdef")
    # Part 1
    start = perf_counter()
    print(f"Part 1 Started:")
    result1 = part1(data)
    t1 = perf_counter() - start
    print("Part 1:", result1, f"(took {t1:.6f}s)")
    # Part 2
    print(f"Part 2 Started:")
    start = perf_counter()
    result2 = part2(data)
    t2 = perf_counter() - start

    print("Part 2:", result2, f"(took {t2:.6f}s)")



def get_input(day, year, session_cookie):
    url = f"https://adventofcode.com/{year}/day/{day}/input"

    headers = {"Cookie": f"session={session_cookie}"}
    r = requests.get(url, headers=headers)
    r.raise_for_status()
    return r.text.strip("\n")

