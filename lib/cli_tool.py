
import argparse
from lib.models import Task, User

# Store users and their tasks
users = {}


def add_task(args):
    # Find the user or create a new one
    user = users.get(args.user)

    if user is None:
        user = User(args.user)
        users[args.user] = user

    # Create and add the task
    task = Task(args.title)
    user.add_task(task)


def complete_task(args):
    # Find the user
    user = users.get(args.user)

    if user is None:
        print("❌ User not found.")
        return

    # Find the task
    task = user.get_task_by_title(args.title)

    if task is None:
        print("❌ Task not found.")
        return

    # Complete the task
    task.complete()


def main():
    parser = argparse.ArgumentParser(
        description="Task Manager CLI"
    )

    subparsers = parser.add_subparsers(dest="command")

    # Add task command
    add_parser = subparsers.add_parser(
        "add-task",
        help="Add a task for a user"
    )
    add_parser.add_argument("user")
    add_parser.add_argument("title")
    add_parser.set_defaults(func=add_task)

    # Complete task command
    complete_parser = subparsers.add_parser(
        "complete-task",
        help="Complete a user's task"
    )
    complete_parser.add_argument("user")
    complete_parser.add_argument("title")
    complete_parser.set_defaults(func=complete_task)

    args = parser.parse_args()

    if hasattr(args, "func"):
        args.func(args)
    else:
        parser.print_help()


if __name__ == "__main__":
    main()
