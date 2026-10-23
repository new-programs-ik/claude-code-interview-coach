# Strings - starter guide

**Signal words:** palindrome, reverse, anagram, substring, "in place".

**Two pointers:** for palindrome/reverse, put one pointer at each end and move
them toward the middle — O(n) time, O(1) extra space.

**Valid palindrome:** skip non-alphanumeric characters and compare lowercased
letters from both ends until the pointers cross.

**Watch for:** case sensitivity, spaces/punctuation, and Unicode vs ASCII.

**Related:** Valid Palindrome, Reverse String, Valid Anagram.
