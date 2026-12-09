from collections import defaultdict


class Solution:

  def matchReplacement(self, s: str, sub: str, mappings: list[list[str]]) -> bool:
    n, m = len(s), len(sub)
    if m > n:
      return False

    # allowed[old_ch] = set of new_ch that old_ch can become in one step
    allowed: dict[str, set[str]] = defaultdict(set)
    for old_ch, new_ch in mappings:
      allowed[old_ch].add(new_ch)

    for start in range(n - m + 1):
      matched = True
      for offset in range(m):
        target = s[start + offset]
        source = sub[offset]
        if target != source and target not in allowed[source]:
          matched = False
          break
      if matched:
        return True

    return False
