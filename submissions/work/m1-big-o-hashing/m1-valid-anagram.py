def is_anagram(s, t):
    # Count each letter of s, then take away each letter of t.
  if len(s) != len(t):
    return False
  counts = {}

  for char in s:
    counts[char] = counts.get(char, 0) + 1
  for char in t:
    if char not in counts or counts[char] == 0:
      return False
    counts[char] -= 1

  return True


print(is_anagram("anagram", "nagaram"))
print(is_anagram("rat", "car"))
