#!/usr/bin/env python3
"""
fortune-cli: A simple command-line tool to display random fortunes.
"""

import random
import sys

FORTUNES = [
    "The best way to predict the future is to invent it.",
    "Life is what happens when you're busy making other plans.",
    "Be the change that you wish to see in the world.",
    "The only limit to our realization of tomorrow is our doubts today.",
    "In the middle of every difficulty lies opportunity.",
    "It does not matter how slowly you go as long as you do not stop.",
    "Your time is limited, don't waste it living someone else's life.",
    "Tell me and I forget. Teach me and I remember. Involve me and I learn.",
    "He who has a why to live can bear almost any how.",
    "What you get by achieving your goals is not as important as what you become by achieving your goals."
]

def main():
    print(random.choice(FORTUNES))

if __name__ == "__main__":
    main()