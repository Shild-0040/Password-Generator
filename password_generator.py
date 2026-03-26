#!/usr/bin/env python3
"""
Password Generator - 随机密码生成器
"""

import random
import string
import argparse


def generate_password(length=12, use_digits=True, use_uppercase=True, use_special=True):
    """生成随机密码"""
    chars = ""

    if use_digits:
        chars += string.digits
    if use_uppercase:
        chars += string.ascii_uppercase
    if use_special:
        chars += string.punctuation

    # 如果没有选择任何选项，使用小写字母
    if not chars:
        chars = string.ascii_lowercase

    password = ''.join(random.choice(chars) for _ in range(length))
    return password


def main():
    parser = argparse.ArgumentParser(description='密码生成器')
    parser.add_argument('-l', '--length', type=int, default=12, help='密码长度 (默认: 12)')
    parser.add_argument('--no-digits', action='store_true', help='不包含数字')
    parser.add_argument('--no-uppercase', action='store_true', help='不包含大写字母')
    parser.add_argument('--no-special', action='store_true', help='不包含特殊字符')

    args = parser.parse_args()

    password = generate_password(
        length=args.length,
        use_digits=not args.no_digits,
        use_uppercase=not args.no_uppercase,
        use_special=not args.no_special
    )

    print(f"生成的密码: {password}")


if __name__ == '__main__':
    main()