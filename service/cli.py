import argparse

from service.interface.collect import run_print_collected_emails
from service.interface.process import register_conditions_actions_load_rules_run_processor


def main():
    parser = argparse.ArgumentParser(description="📧 EmailOps CLI")
    parser.add_argument("command", choices=["collect", "process"], help="Command to execute")

    args = parser.parse_args()

    if args.command == "collect":
        run_print_collected_emails()
    elif args.command == "process":
        register_conditions_actions_load_rules_run_processor()
    else:
        print("❌ Unknown command")

if __name__ == "__main__":
    main()