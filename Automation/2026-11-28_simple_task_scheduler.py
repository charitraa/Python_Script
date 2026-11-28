"""
A simple, in-memory task scheduler that allows scheduling Python functions
to run after a delay or at a specific future datetime.

It uses Python's `threading.Timer` for asynchronous execution, meaning
scheduled tasks run in separate threads and do not block the main program flow.

This scheduler is suitable for lightweight, short-lived tasks where
persistence or complex scheduling patterns (like cron jobs) are not required.
"""
import datetime
import time
import threading

class SimpleTaskScheduler:
    """
    Manages the scheduling and execution of tasks using threading.Timer.

    Tasks can be scheduled to run after a specific delay or at an exact future
    datetime. Each task runs in its own thread.
    """
    def __init__(self):
        # Stores active threading.Timer objects, mapped by a unique task ID.
        # {task_id: threading.Timer object}
        self._active_tasks = {}
        # Simple counter to generate unique IDs for each scheduled task.
        self._next_task_id = 0

    def _task_executor(self, task_id, func, args, kwargs):
        """
        Internal wrapper function executed by threading.Timer.

        It executes the user-provided function and then cleans up by removing
        the task from the scheduler's active tasks list.
        """
        current_time = datetime.datetime.now().strftime('%H:%M:%S')
        print(f"[{current_time}] Starting task {task_id}...")
        try:
            # Execute the actual user-defined function with its arguments
            func(*args, **kwargs)
        except Exception as e:
            # Log any exceptions that occur during task execution
            print(f"[{current_time}] Error executing task {task_id}: {e}")
        finally:
            # Remove the task from the active list once it has completed (or failed)
            if task_id in self._active_tasks:
                del self._active_tasks[task_id]
            print(f"[{current_time}] Task {task_id} finished. Active tasks remaining: {len(self._active_tasks)}")

    def add_task(self, delay_seconds, func, *args, **kwargs):
        """
        Schedules a function to run after a specified delay in seconds.

        Args:
            delay_seconds (float): The time in seconds to wait before executing the function.
                                   Must be non-negative.
            func (callable): The function to be executed.
            *args: Positional arguments to pass to the function.
            **kwargs: Keyword arguments to pass to the function.

        Returns:
            int or None: A unique ID for the scheduled task, or None if `delay_seconds` is negative.
        """
        if delay_seconds < 0:
            current_time = datetime.datetime.now().strftime('%H:%M:%S')
            print(f"[{current_time}] Warning: Delay_seconds cannot be negative. Not scheduling task.")
            return None

        # Assign a unique ID to the task
        task_id = self._next_task_id
        self._next_task_id += 1

        # Create a threading.Timer object.
        # It will call `_task_executor` after `delay_seconds`.
        # The arguments for `_task_executor` are passed as a tuple.
        timer = threading.Timer(
            delay_seconds,
            self._task_executor,
            args=(task_id, func, args, kwargs)
        )

        # Store the timer object by its ID so we can track or potentially cancel it
        self._active_tasks[task_id] = timer
        timer.start() # Start the timer; it will run its function when the delay expires

        current_time = datetime.datetime.now().strftime('%H:%M:%S')
        print(f"[{current_time}] Scheduled task {task_id} to run in {delay_seconds:.2f} seconds.")
        return task_id

    def add_task_at_time(self, target_datetime, func, *args, **kwargs):
        """
        Schedules a function to run at a specific future datetime.

        Args:
            target_datetime (datetime.datetime): The exact datetime when the function should be executed.
            func (callable): The function to be executed.
            *args: Positional arguments to pass to the function.
            **kwargs: Keyword arguments to pass to the function.

        Returns:
            int or None: A unique ID for the scheduled task, or None if `target_datetime` is in the past.
        """
        now = datetime.datetime.now()
        # Ensure the target time is in the future
        if target_datetime <= now:
            print(f"[{now.strftime('%H:%M:%S')}] Warning: Target datetime {target_datetime.strftime('%Y-%m-%d %H:%M:%S')} is in the past or present. Not scheduling task.")
            return None

        # Calculate the delay until the target datetime
        delay_seconds = (target_datetime - now).total_seconds()
        return self.add_task(delay_seconds, func, *args, **kwargs)

    def cancel_all_tasks(self):
        """
        Cancels all currently scheduled tasks that have not yet started executing.
        """
        current_time = datetime.datetime.now().strftime('%H:%M:%S')
        print(f"[{current_time}] Attempting to cancel all {len(self._active_tasks)} active tasks...")

        # Iterate over a copy of the items to allow modification of the original dictionary
        for task_id, timer in list(self._active_tasks.items()):
            timer.cancel() # Signal the timer to stop if it hasn't started
            # Remove from our internal tracking, as it's now cancelled
            del self._active_tasks[task_id]
        print(f"[{current_time}] All active tasks cancelled.")

    def get_active_task_count(self):
        """
        Returns the number of tasks currently scheduled and active (not yet started).
        """
        return len(self._active_tasks)

# Example Usage
if __name__ == "__main__":
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Starting Simple Task Scheduler Example.")

    # 1. Create an instance of the scheduler
    scheduler = SimpleTaskScheduler()

    # 2. Define some simple functions to be scheduled
    def say_hello(name="World"):
        print(f"    Hello, {name}!")

    def show_time():
        print(f"    Current time is {datetime.datetime.now().strftime('%H:%M:%S')}")

    def countdown(start):
        for i in range(start, 0, -1):
            print(f"    Countdown: {i}...")
            time.sleep(1) # Simulate some work
        print(f"    Liftoff!")

    # 3. Schedule tasks using add_task (delay based)
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Scheduling tasks...")
    scheduler.add_task(2, say_hello) # Runs in 2 seconds
    scheduler.add_task(5, say_hello, "Alice") # Runs in 5 seconds
    scheduler.add_task(3, show_time) # Runs in 3 seconds
    task_id_long = scheduler.add_task(10, countdown, 3) # Runs in 10 seconds, then takes 3 more seconds

    # 4. Schedule a task using add_task_at_time (specific datetime based)
    future_time = datetime.datetime.now() + datetime.timedelta(seconds=7)
    scheduler.add_task_at_time(future_time, say_hello, name="Future Bob")

    # Schedule a task in the past to show error handling
    past_time = datetime.datetime.now() - datetime.timedelta(seconds=1)
    scheduler.add_task_at_time(past_time, say_hello, "Past Charlie") # Should not schedule

    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] All initial tasks scheduled. Main thread continuing...")
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Active tasks count: {scheduler.get_active_task_count()}")

    # 5. The main thread can continue doing other work while tasks run in background.
    # We'll just sleep to allow scheduled tasks to execute.
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Waiting for tasks to run (for 8 seconds)...")
    time.sleep(8)

    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Main thread woke up. Active tasks count: {scheduler.get_active_task_count()}")

    # 6. Demonstrate cancelling remaining tasks
    # The 'countdown' task (task_id_long) and potentially others might still be active.
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Cancelling any remaining tasks...")
    scheduler.cancel_all_tasks()
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Active tasks count after cancellation: {scheduler.get_active_task_count()}")

    # The script will naturally exit once the main thread finishes, and all non-daemon
    # threads (which Timer threads are by default) have completed or been cancelled.
    print(f"[{datetime.datetime.now().strftime('%H:%M:%S')}] Example finished.")
