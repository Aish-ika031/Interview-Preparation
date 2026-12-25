class Solution:
    def flipLights(self, n: int, presses: int) -> int:
        n = min(n, 6)

        start = (1 << n) - 1

        buttons = [
            (1 << n) - 1,
            sum(1 << i for i in range(1, n, 2)),
            sum(1 << i for i in range(0, n, 2)),
            sum(1 << i for i in range(0, n, 3))
        ]

        states = {start}

        for _ in range(presses):
            new_states = set()

            for state in states:
                for b in buttons:
                    new_states.add(state ^ b)

            states = new_states

        return len(states)
