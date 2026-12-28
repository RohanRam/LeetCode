# I_A_W
import numpy as np


class Solution:
    def minLights(self, lights: list[int]) -> int:
        arr = np.asarray(lights, dtype=np.int64)
        n = arr.size

        reach = np.zeros(n, dtype=np.int64)
        pos = np.flatnonzero(arr > 0)
        if pos.size > 0:
            v = arr[pos]
            j = np.maximum(0, pos - v)
            vals = pos + v + 1
            np.maximum.at(reach, j, vals)

        arr = reach.copy()
        if pos.size > 0:
            same = j == pos
            arr[pos[~same]] = np.maximum(0, arr[pos[~same]])

        running_max = np.maximum.accumulate(arr)
        is_new_max = np.empty(n, dtype=bool)
        is_new_max[0] = running_max[0] > 0
        is_new_max[1:] = running_max[1:] > running_max[:-1]

        jump_indices = np.flatnonzero(is_new_max)
        if jump_indices.size == 0:
            return int(np.maximum(0, n + 2) // 3)

        prev_vals = np.concatenate(([0], running_max[jump_indices[:-1]]))
        step_counts = np.maximum(0, jump_indices - prev_vals + 2) // 3
        final_val = running_max[jump_indices[-1]]
        tail_count = np.maximum(0, n - final_val + 2) // 3

        return int(np.sum(step_counts) + tail_count)