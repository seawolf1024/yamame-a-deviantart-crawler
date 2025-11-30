import argparse

def main():
    parser = argparse.ArgumentParser(
        prog='yamame',
        description='A DeviantArt Crawler',
        add_help=True,
    )

    parser.add_argument('--art_id')
    parser.add_argument('--username')
    parser.add_argument('--password')
    parser.add_argument('--output_dir', default='./downloads')

    args = parser.parse_args()
    print(f"Art ID: {args.art_id}")
    print(f"Username: {args.username}")
    print(f"Password: {args.password}")
    print(f"Output Directory: {args.output_dir}")

if __name__ == '__main__':
    main()