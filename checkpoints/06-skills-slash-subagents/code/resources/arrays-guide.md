# Arrays & Hashing - starter guide

**Signal words:** "find a pair", "does X exist", "count of", "seen before".

**Key idea:** a hash map turns an O(n^2) "check every pair" into O(n) — you
remember what you've seen so each lookup is O(1).

**Two Sum in one pass:** walk the array; for each number `x`, check if
`target - x` is already in the map. If yes, you found the pair. If no, store `x`.

**Watch for:** returning indices vs values, duplicate numbers, and empty input.

**Related:** Two Sum, Contains Duplicate, Max in an array, Group Anagrams.
