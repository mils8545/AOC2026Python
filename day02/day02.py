from template import Day


class Day02(Day):
    def part1(self, lines : list[str]) -> str:
        letters = {
            'r' : 0,
            'o' : 1,
            'y' : 2,
            'g' : 3,
            'b' : 4,
            'v' : 5
        }

        result = 0
        current = 'r'
        for c in lines[0]:
            l = letters[current]
            r = letters[c]
            if r > l:
                result += r - l
            else:
                result += r + 6 - l
            current = c

        return f"The total distance travelled is {result}"


    def part2(self, lines : list[str]) -> str:
        current = 'r'
        left = set(['o','y','g','b','v'])
        letters = {
            'r' : 0,
            'o' : 1,
            'y' : 2,
            'g' : 3,
            'b' : 4,
            'v' : 5
        }
        counts = {
            'r' : 0,
            'o' : 0,
            'y' : 0,
            'g' : 0,
            'b' : 0,
            'v' : 0
        }
        for c in lines[0]:
            counts[c] += 1
        for c in counts.keys():
            if counts[c] == 0:
                left.discard(c)
        result = 0

        while len(left) > 0:
            if counts[current] > 1:
                result += 6 * (counts[current] - 1)
            if current == 'r':
                result += 6

            max_dist = 0
            next = current
            for c in left:
                l = letters[current]
                r = letters[c]
                distance = 0
                if r > l:
                    distance += r - l
                else:
                    distance += r + 6 - l
                if distance > max_dist:
                    max_dist = distance
                    next = c
            current = next
            left.discard(current)
            result += max_dist
        result += 6 * (counts[current] - 1)
       
        return f"The maximum distance is {result}"