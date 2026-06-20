#!/usr/bin/env python3
# -*- coding: utf-8 -*-

import argparse

def convert_time(value, from_unit, to_unit):
    # сначала переводим всё в секунды
    if from_unit == 'min':
        seconds = value * 60
    elif from_unit == 'hour':
        seconds = value * 3600
    elif from_unit == 'day':
        seconds = value * 86400
    else: # 'sec'
        seconds = value 

    # затем из сукунд в нужную еденицу
    if to_unit == 'min':
        result = seconds / 60
    elif to_unit == 'hour':
        result = seconds / 3600
    elif to_unit == 'day':
        result = seconds / 86400
    else: # 'sec'
        result = seconds

    return result


def main():
    parser = argparse.ArgumentParser(description="конвертер времени")
    parser.add_argument("value", type=float, help="значение")
    parser.add_argument("from_unit", choices=['sec', 'min', 'hour', 'day'], help="исходная еденица")
    parser.add_argument("to_unit", choices=['sec', 'min', 'hour', 'day'], help="целевая еденица")
    args = parser.parse_args()

    result = convert_time(args.value, args.from_unit, args.to_unit)
    print(f"{args.value} {args.from_unit} = {result} {args.to_unit}")
    
if __name__ == "__main__":
    main()
























