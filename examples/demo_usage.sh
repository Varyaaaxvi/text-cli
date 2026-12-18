#!/bin/bash

echo "Запуск режима pipeline:"
python main.py -i data/input.txt -m pipeline -v

echo "Запуск режима analyzer:"
python main.py -i data/input.txt -m analyzer -v

echo "Справка по программе:"
python main.py --help