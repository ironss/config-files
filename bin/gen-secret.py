#! /usr/bin/env python3
# Secret generator
# Copyright © Stephen Irons 2026

import argparse
import base64
import math
import random
import sys

_alphabets = {
    'base32-crockford': '0123456789ABCDEFGHJKMNPQRSTVWXYZ', 
    'base32-rfc4648'  : 'ABCDEFGHIJKLMNOPQRSTUVWXYZ234567',
    'base24-microsoft': 'BCDFGHJKMPQRTVWXY2346789',
    'base16-hex': '0123456789ABCDEF',
    'base10-decimal': '0123456789',
    'decimal': '0123456789',
    'hex': '0123456789ABCDEF',
    'base2-bin': '01',
    'bin': '01',
}

def gen_secret(pattern, alphabet_map):
    data = []
    total_bits = 0

    for p in pattern:
        if p in alphabet_map:
            alphabet = alphabet_map[p]
            nint = len(alphabet)
            partial_bits = math.log(nint, 2)
            ch = alphabet[random.randrange(0, nint)]
            total_bits += partial_bits
        else:
            ch = p
        data.append(ch)

    secret = ''.join(data)
    return (secret, total_bits)


if __name__ == '__main__':
    parser = argparse.ArgumentParser(description='Generate a Crockford base32 secret')
    parser.add_argument(
        '-p',
        '--pattern',
        type=str,
        default='xxxxx-xxxxx-xxxxx-xxxxx',
        help='Pattern of the generated secret'
    )
    parser.add_argument(
        '-a',
        '--alphabet-name',
        default=None,
        help='Character alphabet by name: one of {}'.format(', '.join(_alphabets.keys()))
    )
    parser.add_argument(
        '-A', 
        '--alphabet',
        default=None,
        help='Characters in the alphabet'
    )
    parser.add_argument(
        '-v',
        '--verbose',
        default=0,
        action='count',
        help="Increase verbosity"
    )
    
    args = parser.parse_args()
    pattern = args.pattern
    
    alphabet = None
    if alphabet is None:
        if args.alphabet:
            alphabet = args.alphabet
            alphabet_name = 'custom'
            
    if alphabet is None:
        if args.alphabet_name:
            alphabet_name = args.alphabet_name
        else:
            alphabet_name = 'base24-microsoft'
        if alphabet_name in _alphabets:
            alphabet = _alphabets[alphabet_name]

    if alphabet is None:
        if alphabet_name:
            print(f'Unknown alphabet {alphabet_name}')
        else:
            print(f'Neither -a/--alphabet-name nor -A/--alphabet given')
            
    alphabet_map = {
        'x': alphabet 
    }
    
    secret, bits = gen_secret(pattern, alphabet_map)
    print(secret)
    if args.verbose >= 1:
        print(bits, file=sys.stderr)

