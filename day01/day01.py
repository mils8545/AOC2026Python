from template import Day


class Day01(Day):
    def part1(self, lines : list[str]) -> str:
        result = 0
        counts : dict[int, int]= {}
        for line in lines:
            value = int(line)
            if value in counts:
                counts[value] += 1
            else:
                counts[value] = 1
        ordered_counts = dict(sorted(counts.items(), key=lambda item: item[1]))
        keys = list(ordered_counts.keys())
        result = keys[-1] * keys[-2] * keys[-3]
        return f"The product of the three most common IDs is {result}"


    def part2(self, lines : list[str]) -> str:
        result = 0
        counts : dict[int, int]= {}
        for line in lines:
            value = int(line)
            if value in counts:
                counts[value] += 1
            else:
                counts[value] = 1
        ordered_counts = dict(sorted(counts.items(), key=lambda item: item[1]))
        keys = list(ordered_counts.keys())
        result = keys[0] * keys[1] * keys[2]
        return f"The product of the three least common IDs is {result}"