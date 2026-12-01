def job_scheduling(jobs):
    jobs.sort(key=lambda x: x[2], reverse=True)
    n=len(jobs)
    max_deadline=max(job[1] for job in jobs)
    job_array=[-1]*max_deadline
    for job_id,dead,prof in jobs:
        for slots in range(max_deadline -1,-1,-1):
            if(job_array[slots]==-1):
                job_array[slots]=job_id
                break
    return job_array        

jobs=[('j1', 1, 30), ('j2', 2, 50), ('j3', 3, 70), ('j4', 4, 90)]
job_scheduling(jobs)
print("Scheduled jobs:",job_scheduling(jobs))