def job_sequencing(jobs):
    sorted_jobs = sorted(jobs, key=lambda x: x[2], reverse=True)
    max_deadline = max(job[1] for job in jobs)
    slots = [-1] * (max_deadline + 1)

    total_profit = 0
    selected_jobs = []

    print(f"\n{'Job':<6} {'Deadline':<10} {'Profit':<10} {'Assigned Slot'}")
    print("-" * 45)

    for job_id, deadline, profit in sorted_jobs:
        assigned = False
        for slot in range(min(deadline, max_deadline), 0, -1):
            if slots[slot] == -1:
                slots[slot] = job_id
                total_profit += profit
                selected_jobs.append((job_id, deadline, profit, slot))
                print(f"{job_id:<6} {deadline:<10} {profit:<10} {slot}")
                assigned = True
                break

        if not assigned:
            print(f"{job_id:<6} {deadline:<10} {profit:<10} Not scheduled")

    return selected_jobs, total_profit


if __name__ == "__main__":
    print("=" * 60)
    print("        JOB SEQUENCING (Greedy Strategy)")
    print("=" * 60)

    jobs1 = [('J1', 2, 100), ('J2', 1, 19), ('J3', 2, 27), ('J4', 1, 25), ('J5', 3, 15)]

    print(f"\nJobs: {jobs1}")
    result, profit = job_sequencing(jobs1)

    print(f"\nSelected Jobs Schedule:")
    print(f"{'Job':<6} {'Deadline':<10} {'Profit':<10} {'Time Slot'}")
    print("-" * 40)
    for job in result:
        print(f"{job[0]:<6} {job[1]:<10} {job[2]:<10} {job[3]}")

    print(f"\nTotal Maximum Profit: {profit}")

    print("\n" + "=" * 60)

    jobs2 = [('A', 4, 70), ('B', 2, 60), ('C', 4, 50), ('D', 3, 40), ('E', 1, 30)]

    print(f"\nJobs: {jobs2}")
    result2, profit2 = job_sequencing(jobs2)
    print(f"\nTotal Maximum Profit: {profit2}")
