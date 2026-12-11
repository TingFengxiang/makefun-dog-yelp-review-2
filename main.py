#!/usr/bin/env python3
"""Print the entry: a dog's one-line Yelp review of living with its human."""

REVIEW_BITS = [
    "★★★★☆ —",
    "Human leaves at 8 smelling of other dogs,",
    "but the 6 p.m. cheese tax is always paid on time and the bed is warm. Would nap here again.",
    "One star off for the bath.",
]

def main():
    print(" ".join(REVIEW_BITS))


if __name__ == "__main__":
    main()
