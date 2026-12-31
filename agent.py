"""Offline signed approval demonstration. Not an identity provider or firewall connector."""
import argparse, hashlib, hmac, json, os

def canonical(data):
    return json.dumps(data, sort_keys=True, separators=(',', ':'), ensure_ascii=False).encode()

def sign(proposal, reviewer, key):
    if not key or not reviewer.strip():
        raise ValueError('Key and reviewer required')
    payload = {'proposal': proposal, 'reviewer': reviewer}
    return {**payload, 'signature': hmac.new(key.encode(), canonical(payload), hashlib.sha256).hexdigest()}

def verify(record, key):
    if not key:
        return False
    try:
        expected = sign(record['proposal'], record['reviewer'], key)['signature']
        return hmac.compare_digest(expected, record['signature'])
    except (KeyError, TypeError, ValueError):
        return False

def main():
    p = argparse.ArgumentParser(description=__doc__)
    p.add_argument('action', choices=['approve','verify'])
    p.add_argument('file')
    p.add_argument('--reviewer')
    args = p.parse_args()
    with open(args.file, encoding='utf-8') as f:
        data = json.load(f)
    key = os.environ.get('APPROVAL_DEMO_KEY')
    if not key:
        p.error('Set APPROVAL_DEMO_KEY (use a random demo-only secret)')
    if args.action == 'approve':
        if not args.reviewer:
            p.error('--reviewer is required')
        print(json.dumps(sign(data, args.reviewer, key), indent=2))
    else:
        valid = verify(data, key)
        print(json.dumps({'signature_valid': valid, 'authorization_checked': False}))
        raise SystemExit(0 if valid else 1)

if __name__ == '__main__':
    main()
