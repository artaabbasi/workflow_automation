import argparse
from script.create_default_owner_user import create_default_admin_user

parser = argparse.ArgumentParser(description='Script to run backend scripts easily.')

parser.add_argument('--default-admin', action='store_true', help='It will add default admin')

args = parser.parse_args()

if not args.default_admin and \
        not args.default_admin and \
        not args.file_branch_admin and \
        not args.migrate_admin and \
        not args.file_agent_admin:
    parser.print_help()

if args.default_admin:
    create_default_admin_user()
