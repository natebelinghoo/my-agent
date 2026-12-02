def run(task: str)-> None:
    messages = [
        {"role": "system", "content": SYSTEM_PROMPT},
        {"role": "user", "content": task},
        ]
    for step in range(1, MAX_STEPS+1):